document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const photoInput = document.getElementById('photoInput');
    const previewImg = document.getElementById('previewImg');
    const placeholder = document.querySelector('.upload-placeholder');
    const styleForm = document.getElementById('styleForm');
    const submitBtn = document.getElementById('submitBtn');
    const resultCard = document.getElementById('resultCard');
    const resultsContent = document.getElementById('resultsContent');

    // Analysis Logic
    if (styleForm) {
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
                const response = await fetch('/analyze/process', {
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

                            ${data.products && data.products.length > 0 ? `
                            <div class="shopping-section">
                                <h4>Curated for You</h4>
                                ${['Clothing', 'Accessory', 'Hairstyle'].map(category => {
                        const items = data.products.filter(p => p.category === category);
                        if (items.length === 0) return '';
                        return `
                                    <div class="category-group">
                                        <div class="category-title">${category}</div>
                                        <div class="products-grid">
                                            ${items.map(item => `
                                                <a href="${item.link}" target="_blank" class="product-card">
                                                    <img src="${item.image}" alt="${item.name}" class="product-image" onerror="this.src='https://placehold.co/400x500?text=No+Image'">
                                                    <div class="product-info">
                                                        <span class="product-brand">${item.brand} <span class="source-badge">${item.source}</span></span>
                                                        <div class="product-name">${item.name}</div>
                                                        <div class="product-price">${item.currency} ${item.price}</div>
                                                    </div>
                                                </a>
                                            `).join('')}
                                        </div>
                                    </div>
                                    `;
                    }).join('')}
                            </div>
                            ` : ''}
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
    }

    // Load Trends Logic
    const loadTrends = async () => {
        const trendsContent = document.getElementById('trendsContent');
        if (!trendsContent) return;

        try {
            const response = await fetch('/api/trends');
            const data = await response.json();

            let html = '';
            for (const [category, items] of Object.entries(data)) {
                if (items.length === 0) continue;

                html += `
                <div class="category-group">
                    <h3 class="category-title" style="margin-top: 2rem; border-bottom: 2px solid var(--primary-pink); padding-bottom: 0.5rem;">${category} Essentials</h3>
                    <div class="products-grid">
                        ${items.map(item => `
                            <a href="${item.link}" target="_blank" class="product-card">
                                <img src="${item.image}" alt="${item.name}" class="product-image" onerror="this.src='https://placehold.co/400x500?text=No+Image'">
                                <div class="product-info">
                                    <span class="product-brand">${item.brand} <span class="source-badge">${item.source}</span></span>
                                    <div class="product-name">${item.name}</div>
                                    <div class="product-price">${item.currency} ${item.price}</div>
                                </div>
                            </a>
                        `).join('')}
                    </div>
                </div>
                `;
            }
            trendsContent.innerHTML = html || '<p>No trends found available right now.</p>';

        } catch (error) {
            console.error('Error loading trends:', error);
            trendsContent.innerHTML = '<p>Could not load trending items.</p>';
        }
    };

    loadTrends();
});
