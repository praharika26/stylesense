document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const photoInput = document.getElementById('photoInput');
    const previewImg = document.getElementById('previewImg');
    const placeholder = document.querySelector('.upload-placeholder');
    const styleForm = document.getElementById('styleForm');
    const submitBtn = document.getElementById('submitBtn');
    const resultCard = document.getElementById('resultCard');
    const resultsContent = document.getElementById('resultsContent');

    dropZone.addEventListener('click', () => photoInput.click());

    photoInput.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = (e) => {
                previewImg.src = e.target.result;
                previewImg.classList.remove('hidden');
                placeholder.classList.add('hidden');
            };
            reader.readAsDataURL(file);
        }
    });

    styleForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const file = photoInput.files[0];
        if (!file) {
            alert('Please upload a photo first!');
            return;
        }

        submitBtn.disabled = true;
        submitBtn.innerText = 'Analyzing Style...';
        resultCard.classList.remove('hidden');
        resultsContent.innerHTML = '<div class="loader"></div><p style="text-align:center">Our AI is analyzing your skin tone and generating recommendations...</p>';

        const formData = new FormData();
        formData.append('photo', file);
        formData.append('gender', document.getElementById('gender').value);
        formData.append('occasion', document.getElementById('occasion').value);

        try {
            const response = await fetch('/analyze', {
                method: 'POST',
                body: formData
            });
            const data = await response.json();

            if (data.status === 'success') {
                resultsContent.innerHTML = `
                    <div class="result-header">
                        <span class="badge">Skin Tone: ${data.skin_tone}</span>
                        <h3>Style Strategy for ${data.occasion}</h3>
                    </div>
                    <div class="result-body">
                        <p>${data.message}</p>
                        <div class="palette-preview">
                            <p>Recommended Colors:</p>
                            <div class="colors">
                                ${data.colors ? data.colors.map(color => `
                                    <div class="color-swatch" style="background:${color}" title="${color}"></div>
                                `).join('') : ''}
                            </div>
                        </div>
                    </div>
                `;
            }
        } catch (error) {
            console.error('Error:', error);
            resultsContent.innerHTML = '<p>Error analyzing style. Please try again.</p>';
        } finally {
            submitBtn.disabled = false;
            submitBtn.innerText = 'Generate Recommendations';
        }
    });
});
