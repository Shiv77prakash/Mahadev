let currentFile = null;

function clearUI() {
    document.getElementById("result").innerText = "";
    document.getElementById("confidence").innerText = "";
    document.getElementById("hash").innerText = "";
    document.getElementById("storeBlockchainBtn").style.display = "none";
}

function verifyFile() {
    let file = document.getElementById("fileInput").files[0];

    if (!file) {
        alert("Select file first ⚠️");
        return;
    }

    currentFile = file;
    clearUI();

    document.getElementById("result").innerText = "Processing... ⏳";

    let formData = new FormData();
    formData.append("file", file);

    fetch("/verify", {
        method: "POST",
        body: formData
    })
    .then(res => {
        if (!res.ok) {
            throw new Error("Server error");
        }
        return res.json();
    })
    .then(data => {

        console.log("Response:", data); // 🔥 DEBUG

        if (data.error) {
            document.getElementById("result").innerText = data.error;
            return;
        }

        let typeText = data.type === "image" ? "📸 Image" : "🎥 Video";

        let aiText;
        if (data.ai_generated) {
            aiText = "⚠️ Ai generated";
        } else {
            aiText = "✅ Real";
        }

        let blockchainText = data.verified ? 
            "Blockchain: Verified ✅" : 
            "Blockchain: Not Verified ❌";

        document.getElementById("result").innerText =
            typeText + " → " + aiText;

        document.getElementById("confidence").innerText =
            blockchainText;

        if (data.hash) {
            document.getElementById("hash").innerText = `File Hash: ${data.hash}`;
        }

        if (data.store_required) {
            document.getElementById("storeBlockchainBtn").style.display = "inline-block";
        }

    })
    .catch(err => {
        console.error(err);
        document.getElementById("result").innerText =
            "Error processing file ❌";
    });
}

function upload() {
    let file = document.getElementById("videoFile").files[0];
    let formData = new FormData();
    formData.append("video", file);

    fetch("/upload", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerText =
            "Prediction: " + data.prediction + "\nHash: " + data.hash;
    });
}

function storeOnBlockchain() {
    document.getElementById("hash").innerText = "Storing on blockchain... ⏳";

    fetch("/store", {
        method: "POST"
    })
    .then(res => {
        if (!res.ok) {
            throw new Error("Server error");
        }
        return res.json();
    })
    .then(data => {
        console.log("Blockchain Response:", data); // 🔥 DEBUG

        if (data.error) {
            document.getElementById("hash").innerText = data.error;
            return;
        }

        document.getElementById("hash").innerText = `Blockchain: Verified ✅ (Hash: ${data.hash})`;
    })
    .catch(err => {
        console.error("Error:", err);
        document.getElementById("hash").innerText = "Blockchain: Error ❌";
    });
}

// Add event listener for the Store on Blockchain button
document.getElementById("storeBlockchainBtn").addEventListener("click", storeOnBlockchain);