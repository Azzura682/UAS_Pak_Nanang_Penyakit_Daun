"""ML ENGINEER
Training MobileNetV2, fine-tuning, evaluasi accuracy/F1/confusion matrix, dan prediksi.
"""
from pathlib import Path
import argparse
import json
import numpy as np
import tensorflow as tf
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_DISEASES = {"Bacterial Blight", "Blast", "Brown Spot", "Leaf Smut"}
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
SEED = 42

def train_model(data_dir, augmentation="on", epochs_head=8, epochs_finetune=5):
    data_dir = Path(data_dir)
    if not data_dir.exists():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {data_dir.resolve()}")

    train_raw = tf.keras.utils.image_dataset_from_directory(
        data_dir, validation_split=0.2, subset="training", seed=SEED,
        image_size=IMG_SIZE, batch_size=BATCH_SIZE, label_mode="int", shuffle=True
    )
    val_raw = tf.keras.utils.image_dataset_from_directory(
        data_dir, validation_split=0.2, subset="validation", seed=SEED,
        image_size=IMG_SIZE, batch_size=BATCH_SIZE, label_mode="int", shuffle=False
    )
    class_names = train_raw.class_names
    missing = REQUIRED_DISEASES - set(class_names)
    if missing:
        raise ValueError("Empat kelas penyakit wajib belum tersedia: " + ", ".join(sorted(missing)))

    aug = tf.keras.Sequential([
        tf.keras.layers.RandomFlip("horizontal"),
        tf.keras.layers.RandomRotation(0.08),
        tf.keras.layers.RandomZoom(0.12)
    ], name="standard_augmentation")

    def prep_train(images, labels):
        images = tf.cast(images, tf.float32)
        if augmentation == "on":
            images = aug(images, training=True)
        return tf.keras.applications.mobilenet_v2.preprocess_input(images), labels

    def prep_val(images, labels):
        return tf.keras.applications.mobilenet_v2.preprocess_input(
            tf.cast(images, tf.float32)), labels

    auto = tf.data.AUTOTUNE
    train_ds = train_raw.map(prep_train, num_parallel_calls=auto).prefetch(auto)
    val_ds = val_raw.map(prep_val, num_parallel_calls=auto).prefetch(auto)

    base = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3), include_top=False, weights="imagenet"
    )
    base.trainable = False
    inputs = tf.keras.Input(shape=(224, 224, 3))
    x = base(inputs, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dropout(0.25)(x)
    outputs = tf.keras.layers.Dense(len(class_names), activation="softmax")(x)
    model = tf.keras.Model(inputs, outputs)

    model.compile(optimizer=tf.keras.optimizers.Adam(1e-3),
                  loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(train_ds, validation_data=val_ds, epochs=epochs_head)

    base.trainable = True
    for layer in base.layers[:-30]:
        layer.trainable = False
    for layer in base.layers:
        if isinstance(layer, tf.keras.layers.BatchNormalization):
            layer.trainable = False
    model.compile(optimizer=tf.keras.optimizers.Adam(1e-5),
                  loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(train_ds, validation_data=val_ds, epochs=epochs_finetune)

    y_true, y_pred = [], []
    for images, labels in val_ds:
        probs = model.predict(images, verbose=0)
        y_true.extend(labels.numpy().tolist())
        y_pred.extend(np.argmax(probs, axis=1).tolist())

    accuracy = accuracy_score(y_true, y_pred)
    macro_f1 = f1_score(y_true, y_pred, average="macro", zero_division=0)
    report = classification_report(
        y_true, y_pred, labels=list(range(len(class_names))),
        target_names=class_names, output_dict=True, zero_division=0
    )
    cm = confusion_matrix(y_true, y_pred, labels=list(range(len(class_names))))

    out_dir = ROOT / "models"
    report_dir = ROOT / "reports"
    out_dir.mkdir(exist_ok=True)
    report_dir.mkdir(exist_ok=True)
    suffix = "aug_on" if augmentation == "on" else "aug_off"
    model_path = out_dir / f"rice_leaf_mobilenetv2_{suffix}.keras"
    report_path = report_dir / f"{suffix}_classification_report.json"
    cm_path = report_dir / f"{suffix}_confusion_matrix.csv"
    model.save(model_path)
    (ROOT / "class_names.txt").write_text("\n".join(class_names) + "\n", encoding="utf-8")
    report_path.write_text(json.dumps({
        "accuracy": float(accuracy), "macro_f1": float(macro_f1),
        "augmentation": augmentation, "class_names": class_names, "report": report
    }, indent=2), encoding="utf-8")
    np.savetxt(cm_path, cm, delimiter=",", fmt="%d",
               header=",".join(class_names), comments="")

    try:
        from roles.data_engineer import save_experiment
        save_experiment(suffix, augmentation, accuracy, macro_f1, model_path, report_path)
    except Exception:
        pass

    return {"accuracy": float(accuracy), "macro_f1": float(macro_f1),
            "model": str(model_path), "report": str(report_path),
            "confusion_matrix": str(cm_path), "classes": class_names}

def load_model(model_path=None):
    path = Path(model_path) if model_path else ROOT / "models" / "rice_leaf_mobilenetv2.keras"
    if not path.exists():
        # Pilih model hasil training dengan augmentasi sebagai default.
        alternate = ROOT / "models" / "rice_leaf_mobilenetv2_aug_on.keras"
        if alternate.exists():
            path = alternate
        else:
            return None
    return tf.keras.models.load_model(path)

def predict_image(model, pil_image, class_names_path=None):
    image = pil_image.convert("RGB").resize(IMG_SIZE)
    arr = np.asarray(image, dtype=np.float32)
    arr = tf.keras.applications.mobilenet_v2.preprocess_input(arr)
    probabilities = model.predict(np.expand_dims(arr, axis=0), verbose=0)[0]
    if class_names_path is None:
        class_names_path = ROOT / "class_names.txt"
    path = Path(class_names_path)
    classes = [x.strip() for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    if len(classes) != len(probabilities):
        raise ValueError("Jumlah label di class_names.txt tidak cocok dengan output model.")
    order = np.argsort(probabilities)[::-1]
    best = int(order[0])
    second = int(order[1]) if len(order) > 1 else best
    return {
        "label": classes[best], "score": float(probabilities[best]),
        "second_label": classes[second],
        "second_score": float(probabilities[second]),
        "all_scores": {classes[i]: float(probabilities[i]) for i in order}
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_dir", default=str(ROOT / "dataset"))
    parser.add_argument("--augmentation", choices=["on", "off"], default="on")
    parser.add_argument("--epochs_head", type=int, default=8)
    parser.add_argument("--epochs_finetune", type=int, default=5)
    args = parser.parse_args()
    result = train_model(args.data_dir, args.augmentation,
                         args.epochs_head, args.epochs_finetune)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
