# 🧪 NutriO Testing Guide

## Backend Testing

### 1. Health Check

Test apakah backend running:

```bash
# PowerShell
Invoke-RestMethod -Uri "https://nutrio-backend-31c2.onrender.com" -Method GET

# Bash/Linux
curl https://nutrio-backend-31c2.onrender.com
```

**Expected Response:**
```json
{
  "message": "NutriO API",
  "version": "2.0.0",
  "status": "running",
  "model_loaded": true,
  "endpoints": {
    "health": "/health",
    "predict": "/api/predict"
  }
}
```

### 2. API Documentation

Buka browser dan akses:
```
https://nutrio-backend-31c2.onrender.com/docs
```

Ini akan membuka interactive API documentation (Swagger UI).

### 3. Test Prediction Endpoint

#### Using cURL (Bash/Linux)

```bash
curl -X POST "https://nutrio-backend-31c2.onrender.com/api/predict" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/food-image.jpg"
```

#### Using PowerShell

```powershell
$imagePath = "C:\path\to\food-image.jpg"
$uri = "https://nutrio-backend-31c2.onrender.com/api/predict"

$form = @{
    file = Get-Item -Path $imagePath
}

Invoke-RestMethod -Uri $uri -Method Post -Form $form
```

#### Using Python

```python
import requests

url = "https://nutrio-backend-31c2.onrender.com/api/predict"
files = {"file": open("food-image.jpg", "rb")}

response = requests.post(url, files=files)
print(response.json())
```

**Expected Response:**
```json
{
  "success": true,
  "food_name": "pizza",
  "confidence": 0.95,
  "nutrition_per_100g": {
    "calories": 266,
    "protein": 11.4,
    "fat": 10.4,
    "carbohydrates": 33.0,
    "fiber": 2.3,
    "sugar": 3.6,
    "sodium": 598,
    "cholesterol": 17,
    ...
  },
  "estimated_portion_g": 150,
  "alternatives": [
    {
      "food_name": "flatbread",
      "confidence": 0.78
    }
  ]
}
```

## Frontend Testing

### Manual Testing Checklist

#### ✅ Homepage
- [ ] Page loads without errors
- [ ] Navigation menu visible
- [ ] "Start Scanning" button works
- [ ] Responsive on mobile and desktop

#### ✅ Scan Page
- [ ] Camera/file upload UI visible
- [ ] Can select image from device
- [ ] Upload button enabled after selecting image
- [ ] Loading state shows during prediction
- [ ] Error handling for large files
- [ ] Error handling for non-image files

#### ✅ Results Display
- [ ] Food name displayed correctly
- [ ] Confidence score shown as percentage
- [ ] Nutrition card displays all values
- [ ] Values are formatted correctly (units shown)
- [ ] Alternative predictions shown (if any)
- [ ] Image preview displayed

#### ✅ API Integration
- [ ] No CORS errors in console (F12)
- [ ] API calls complete successfully
- [ ] Proper error messages on failure
- [ ] Retry mechanism works

#### ✅ Responsive Design
- [ ] Works on mobile (320px - 480px)
- [ ] Works on tablet (768px - 1024px)
- [ ] Works on desktop (1280px+)
- [ ] Touch interactions work on mobile
- [ ] Buttons are properly sized for touch

### Browser Testing

Test pada browsers berikut:
- [ ] Chrome/Edge (Chromium)
- [ ] Firefox
- [ ] Safari (macOS/iOS)
- [ ] Mobile browsers (Chrome Mobile, Safari Mobile)

### Performance Testing

```bash
# Lighthouse CI
npm install -g @lhci/cli
lhci autorun --collect.url=https://your-frontend.vercel.app
```

Target scores:
- Performance: > 90
- Accessibility: > 95
- Best Practices: > 90
- SEO: > 90

## Load Testing

### Backend Load Test

Using Apache Bench:

```bash
# Install ab (Apache Bench)
# Ubuntu/Debian: sudo apt-get install apache2-utils
# macOS: brew install apache-bench

# Test health endpoint (100 requests, 10 concurrent)
ab -n 100 -c 10 https://nutrio-backend-31c2.onrender.com/
```

### Expected Performance

**Backend (Render Free Tier):**
- Cold start: ~30 seconds (first request after sleep)
- Warm response: < 2 seconds (health check)
- Prediction: 3-5 seconds (depends on image size)
- Model load time: ~10 seconds (on startup)

**Frontend (Vercel):**
- Initial page load: < 2 seconds
- Route transitions: < 500ms
- API calls: 3-5 seconds (backend dependent)

## Integration Testing

### End-to-End Test Flow

1. **Navigate to Homepage**
   ```
   Expected: Page loads, hero section visible
   ```

2. **Go to Scan Page**
   ```
   Expected: Upload UI appears
   ```

3. **Upload Food Image**
   ```
   Test images to try:
   - Pizza
   - Burger
   - Salad
   - Fruit (apple, banana)
   - Rice dish
   - Pasta
   ```

4. **Wait for Prediction**
   ```
   Expected: 
   - Loading spinner shows
   - Prediction completes in 3-5s
   - Results displayed
   ```

5. **Verify Results**
   ```
   Expected:
   - Food name matches image
   - Confidence > 70%
   - Nutrition values present
   - No console errors
   ```

## Error Testing

### Test Error Scenarios

#### 1. Backend Down
Simulate: Stop backend or use wrong URL

**Expected:**
- Friendly error message
- Suggestion to retry
- No app crash

#### 2. Invalid Image
Upload: Non-image file (PDF, TXT, etc)

**Expected:**
- Validation error before upload
- Clear error message

#### 3. Large Image
Upload: Image > 10MB

**Expected:**
- File size validation
- Error message with size limit

#### 4. Network Timeout
Simulate: Slow 3G connection

**Expected:**
- Loading state persists
- Timeout after 30s
- Error message shown

#### 5. Invalid Response
Simulate: Malformed JSON response

**Expected:**
- Graceful error handling
- Generic error message
- App remains functional

## Automated Testing

### Backend Unit Tests (Future)

```bash
cd backend
pytest tests/ -v
```

### Frontend Component Tests (Future)

```bash
cd frontend
npm test
```

### E2E Tests with Playwright (Future)

```bash
cd frontend
npx playwright test
```

## Monitoring

### Production Monitoring Checklist

- [ ] Setup error tracking (Sentry, LogRocket)
- [ ] Enable Vercel Analytics
- [ ] Monitor Render logs
- [ ] Setup uptime monitoring (UptimeRobot, Pingdom)
- [ ] Track API response times
- [ ] Monitor model prediction accuracy

### Logs Access

**Backend (Render):**
```bash
# Via Render CLI
render logs nutrio-backend

# Or check Render Dashboard → Logs
```

**Frontend (Vercel):**
```bash
# Via Vercel CLI
vercel logs

# Or check Vercel Dashboard → Deployments → Logs
```

## Common Issues & Solutions

### Issue: Backend returns 503
**Cause:** Render free tier sleep  
**Solution:** Wait 30s for first request, subsequent requests will be fast

### Issue: CORS error
**Cause:** Backend not allowing frontend origin  
**Solution:** Check backend CORS config, ensure frontend URL is allowed

### Issue: Prediction timeout
**Cause:** Large image or cold start  
**Solution:** 
- Resize images on client side before upload
- Increase timeout to 60s
- Wait for model to load (first prediction after deploy)

### Issue: "Model not loaded"
**Cause:** Model download failed or still loading  
**Solution:**
- Check Render logs for HuggingFace errors
- Verify HF_MODEL_REPO env variable
- Restart backend service

### Issue: Low confidence scores
**Cause:** Image quality or food not in training data  
**Solution:**
- Use clear, well-lit photos
- Ensure food is in frame
- Try different angle
- Check if food is in supported 104 classes

## Test Data

### Supported Food Categories (104 classes from Food101)

Common foods that work well:
- Pizza, Hamburger, Hot Dog
- Sushi, Sashimi
- Ice Cream, Cheesecake, Chocolate Cake
- French Fries, Onion Rings
- Caesar Salad, Greek Salad
- Chicken Wings, Fried Chicken
- Spaghetti, Lasagna, Ravioli
- Apple Pie, Strawberry Shortcake
- And 85+ more...

### Sample Test Images

You can find test images at:
- [Food101 Dataset](https://www.kaggle.com/datasets/dansbecker/food-101)
- [Unsplash Food](https://unsplash.com/s/photos/food)
- Take your own food photos!

---

**Happy Testing! 🧪✨**
