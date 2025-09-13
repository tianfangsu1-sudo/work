import torch
from torchvision import transforms
from PIL import Image

# 和训练时一致的模型结构
class Net(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = torch.nn.Linear(28 * 28, 64)
        self.fc2 = torch.nn.Linear(64, 64)
        self.fc3 = torch.nn.Linear(64, 64)
        self.fc4 = torch.nn.Linear(64, 10)

    def forward(self, x):
        x = torch.nn.functional.relu(self.fc1(x))
        x = torch.nn.functional.relu(self.fc2(x))
        x = torch.nn.functional.relu(self.fc3(x))
        x = torch.nn.functional.log_softmax(self.fc4(x), dim=1)
        return x


def predict_image(image_path, model_path="mnist_model.pth"):
    # 图像预处理（灰度、缩放到28x28、转tensor）
    transform = transforms.Compose([
        transforms.Grayscale(),        # 转灰度
        transforms.Resize((28, 28)),   # 调整大小
        transforms.ToTensor(),         # 转tensor，范围[0,1]
    ])

    img = Image.open(image_path)
    img = transform(img).view(-1, 28 * 28)  # 拉平成一维向量

    # 加载模型
    model = Net()
    model.load_state_dict(torch.load(model_path))
    model.eval()

    # 推理
    with torch.no_grad():
        output = model(img)
        prediction = torch.argmax(output, dim=1).item()

    return prediction


if __name__ == "__main__":
    path = "Untitled1.png"  # 你要预测的图片路径
    result = predict_image(path)
    print(f"模型预测结果: {result}")
