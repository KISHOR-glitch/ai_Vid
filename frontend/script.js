console.log("JS loaded!");

// ---------- UPLOAD RESUME ----------
document.getElementById("uploadForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const fileInput = document.getElementById("resumeFile");
    const file = fileInput.files[0];

    if (!file) {
        document.getElementById("status").innerText = "Please upload a file!";
        return;
    }

    const formData = new FormData();
    formData.append("resume", file);

    document.getElementById("status").innerText = "Uploading...";

    try {
        const res = await fetch("http://127.0.0.1:8000/api/upload-resume/", {
            method: "POST",
            body: formData
        });

        const data = await res.json();
        document.getElementById("status").innerText = data.message;

        // Store cleaned text secretly (hidden)
        if (data.text) {
            document.getElementById("cleanedText").innerText = data.text;
        }

    } catch (err) {
        document.getElementById("status").innerText = "Upload failed!";
        console.error(err);
    }
});


// ---------- GENERATE SCRIPT ----------
document.getElementById("generateBtn").addEventListener("click", async function () {

    const cleanedText = document.getElementById("cleanedText").innerText;

    if (!cleanedText.trim()) {
        alert("Upload a resume first!");
        return;
    }

    document.getElementById("videoScript").innerText = "Generating script...";

    try {
        const res = await fetch("http://127.0.0.1:8000/api/generate-script/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: cleanedText })
        });

        const data = await res.json();
        document.getElementById("videoScript").innerText = data.script;

    } catch (err) {
        document.getElementById("videoScript").innerText = "Failed to generate script!";
        console.error(err);
    }
});
