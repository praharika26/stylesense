# Roadmap: StyleSense AI

## Phase 1: Foundation & Project Structure (Current)
- [x] Create project directories
- [x] Initialize virtual environment
- [x] Install core dependencies: Flask, Groq, OpenCV, Pillow, NumPy
- [x] Create basic Flask application structure

## Phase 2: Branding & UI Design
- [x] Implement Pink & White theme with modern aesthetics
- [x] Create landing page with photo upload capability
- [x] Build responsive results dashboard for styling advice

## Phase 3: Image Processing (Skin Tone Analysis)
- [x] Implement OpenCV face detection
- [x] Create color analysis logic using Pillow/NumPy to determine skin tone
- [x] Map detected colors to skin tone categories (Fair, Medium, Olive, Deep)

## Phase 4: AI Integration (Groq)
- [x] Configure Groq API client with LLaMA 3.3 70B
- [x] Engineer prompts to handle skin tone, gender, and occasion data
- [x] Implement fallback recommendations for when API is unavailable

## Phase 5: Styling Engine & Shopping Links
- [x] Create recommendation mapping for different dress codes
- [x] Integrate curated shopping links for Indian retailers (Myntra, Zara, Amazon)
- [x] Add hairstyle and accessory suggestions

## Phase 6: Polish & Deployment
- [ ] Add smooth JS animations (GSAP or similar)
- [ ] Final UI/UX testing
- [x] Documentation and setup guide

## Phase 7: Route Separation
- [x] Create `templates/trends.html` for dedicated trends page
- [x] Refactor `index.html` to separate landing/analysis and trends
- [x] Update `app.py` with `/trends` route rendering the template
- [x] Update Navigation links and routing logic
