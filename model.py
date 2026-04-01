import torch
from torchvision import transforms, models
from PIL import Image

# ✅ Load model (only once)
model = models.resnet18(weights=None)
model.fc = torch.nn.Linear(model.fc.in_features, 2)

# ✅ Load trained weights
model.load_state_dict(torch.load("ai_model.pth", map_location=torch.device('cpu')))
model.eval()

# ✅ Transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

# ✅ Prediction function
def analyze_media(image):
    img = Image.fromarray(image)
    img = transform(img).unsqueeze(0)

    with torch.no_grad():
        output = model(img)
        probs = torch.softmax(output, dim=1)

    real_prob = probs[0][1].item()
    ai_prob = probs[0][0].item()

    if ai_prob > real_prob:
        return {
            "result": "Aigenerated",
            "confidence": float(round(ai_prob, 2)),
            "ai_generated": True
        }
    else:
        return {
            "result": "Real",
            "confidence": float(round(real_prob, 2)),
            "ai_generated": False
        }