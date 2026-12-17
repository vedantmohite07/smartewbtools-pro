// Password Length Slider
function updateLength(val) {
    document.getElementById("lengthVal").innerText = val;
}

// Copy Generated Password
function copyPassword() {
    const pwdInput = document.getElementById("passwordOutput");
    pwdInput.select();
    pwdInput.setSelectionRange(0, 99999);
    navigator.clipboard.writeText(pwdInput.value);

    const btn = document.getElementById("copyBtn");
    btn.innerText = "Copied! ✓";
    btn.style.backgroundColor = "#16a34a";

    setTimeout(() => {
        btn.innerText = "Copy";
        btn.style.backgroundColor = "#0284c7";
    }, 2000);
}

// Live Word & Character Counter
function analyzeText() {
    const text = document.getElementById("textInput").value;
    
    const charCount = text.length;
    const charNoSpaceCount = text.replace(/\s+/g, "").length;
    
    const trimmed = text.trim();
    const words = trimmed === "" ? [] : trimmed.split(/\s+/);
    const wordCount = words.length;
    
    const sentences = trimmed === "" ? [] : trimmed.split(/[.!?]+/).filter(s => s.trim().length > 0);
    const sentenceCount = sentences.length;
    
    const minutes = Math.ceil(wordCount / 200);
    const readTime = wordCount === 0 ? "0 min" : minutes + " min";

    document.getElementById("wordCount").innerText = wordCount;
    document.getElementById("charCount").innerText = charCount;
    document.getElementById("charNoSpaceCount").innerText = charNoSpaceCount;
    document.getElementById("sentenceCount").innerText = sentenceCount;
    document.getElementById("readTime").innerText = readTime;
}

// Copy Word Counter Text
function copyText() {
    const textArea = document.getElementById("textInput");
    if (!textArea.value) return;
    navigator.clipboard.writeText(textArea.value);
    
    const btn = document.getElementById("copyTextBtn");
    btn.innerText = "Copied! ✓";
    setTimeout(() => {
        btn.innerText = "Copy Text";
    }, 2000);
}

// Clear Word Counter Text
function clearText() {
    document.getElementById("textInput").value = "";
    analyzeText();
}