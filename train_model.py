import torch
import torchvision
from torchvision import datasets, transforms, models
from torch import nn, optim

# =========================
# 🔧 SETTINGS
# =========================
BATCH_SIZE = 32
EPOCHS = 5
DATASET_PATH = "dataset"   # 👈 तुम्हारा dataset folder
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# =========================
# 🔄 TRANSFORMS
# =========================
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

# =========================
# 📂 LOAD DATASET
# =========================
train_data = datasets.ImageFolder(
    root=f"{DATASET_PATH}/train",
    transform=transform
)

test_data = datasets.ImageFolder(
    root=f"{DATASET_PATH}/test",
    transform=transform
)

train_loader = torch.utils.data.DataLoader(
    train_data, batch_size=BATCH_SIZE, shuffle=True
)

test_loader = torch.utils.data.DataLoader(
    test_data, batch_size=BATCH_SIZE
)

# 🔍 Check classes
print("Classes:", train_data.classes)

# =========================
# 🧠 MODEL
# =========================
model = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)

# Change last layer (2 classes: real/fake)
model.fc = nn.Linear(model.fc.in_features, 2)
model = model.to(DEVICE)

# =========================
# ⚙️ LOSS + OPTIMIZER
# =========================
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# =========================
# 🚀 TRAINING
# =========================
for epoch in range(EPOCHS):
    model.train()
    total_loss = 0
    correct = 0
    total = 0

    for images, labels in train_loader:
        images, labels = images.to(DEVICE), labels.to(DEVICE)
        outputs = model(images)
        loss = criterion(outputs, labels)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

        # Accuracy calculation
        _, predicted = torch.max(outputs, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

    acc = 100 * correct / total

    print(f"Epoch {epoch+1}/{EPOCHS} | Loss: {total_loss:.2f} | Accuracy: {acc:.2f}%")

# =========================
# 💾 SAVE MODEL
# =========================
torch.save(model.state_dict(), "ai_model.pth")

print("🔥 Model Training Complete & Saved as ai_model.pth")