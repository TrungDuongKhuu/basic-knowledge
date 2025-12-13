import os 

CATEGORY_ANIMAL_MAP = {
    16: "bird",
    17: "cat",
    18: "dog",
    19: "horse",
    20: "sheep",
    21: "cow",
    22: "elephant",
    23: "bear",
    24: "zebra",
    25: "giraffe"
}

# Folder
ROOT = None
DATASET = None
RAW_IMAGE = None
DATA_PROCESSED = None
IMAGE_PROCESSED = None
MODELS = None
MODELS_TEXT = None
ANNOTATIONS = None

# Files 
FILE_ANNOTATIONS = None
FILE_ANNOTATIONS_FILTERED = None
FILE_QANDA = None

def config_from_root(root: str):
    global ROOT, DATASET, RAW_IMAGE, DATA_PROCESSED, IMAGE_PROCESSED, MODELS, MODELS_TEXT, ANNOTATIONS, \
            FILE_ANNOTATIONS, FILE_ANNOTATIONS_FILTERED, FILE_QANDA

    ROOT = root

    DATASET = os.path.join(ROOT, "dataset")
    RAW_IMAGE = os.path.join(DATASET, "images")
    DATA_PROCESSED = os.path.join(DATASET, "processed")
    IMAGE_PROCESSED = os.path.join(DATA_PROCESSED, "images")
    ANNOTATIONS = os.path.join(DATASET, "annotations")

    MODELS = os.path.join(ROOT, "models")
    MODELS_TEXT = os.path.join(MODELS, "text")

    FILE_ANNOTATIONS = os.path.join(ANNOTATIONS, "instances_train2017.json")
    FILE_ANNOTATIONS_FILTERED = os.path.join(ANNOTATIONS, "annotations_filtered" ,"filtered_instances_train2017.json")
    FILE_QANDA = os.path.join(DATASET, "qanda", "questions_answers.json")