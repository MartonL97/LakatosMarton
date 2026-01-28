# API Contracts & Integration Plan

## Backend Implementation

### 1. Contact Form Endpoint

**Endpoint:** `POST /api/contact`

**Request Body:**
```json
{
  "name": "string",
  "email": "string",
  "subject": "string",
  "message": "string"
}
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Thank you! Your message has been sent successfully.",
  "id": "contact_request_id"
}
```

**Response (Error):**
```json
{
  "success": false,
  "message": "Error message"
}
```

### 2. MongoDB Model

**Collection:** `contact_requests`

**Schema:**
```python
{
  "id": "uuid",
  "name": "string",
  "email": "string", 
  "subject": "string",
  "message": "string",
  "created_at": "datetime",
  "status": "string" (pending/sent/failed)
}
```

### 3. Email Service

**SMTP Configuration:**
- Host: smtp.gmail.com
- Port: 587
- TLS: True
- Username: songyfalc97@gmail.com
- Password: App password (from .env)
- Recipient: m.marci56@yahoo.com

**Email Template:**
- Subject: "New Contact Request: {subject}"
- Body: Contact details with name, email, subject, message

## Frontend Integration

### Changes Required:

**File:** `/app/frontend/src/pages/Home.jsx`

Replace mock import and function:
- Remove: `import { submitContactForm } from '../mock'`
- Add: Real API call using axios to `${BACKEND_URL}/api/contact`

**Mock Data to Remove:**
- `submitContactForm` function from mock.js

**Real Implementation:**
```javascript
const handleSubmit = async (e) => {
  e.preventDefault();
  setIsSubmitting(true);
  
  try {
    const response = await axios.post(`${BACKEND_URL}/api/contact`, formData);
    if (response.data.success) {
      toast({ title: "Success!", description: response.data.message });
      setFormData({ name: '', email: '', subject: '', message: '' });
    }
  } catch (error) {
    toast({ 
      title: "Error", 
      description: error.response?.data?.message || "Something went wrong",
      variant: "destructive" 
    });
  } finally {
    setIsSubmitting(false);
  }
};
```

## Environment Variables

### Backend (.env)
```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=songyfalc97@gmail.com
SMTP_PASSWORD=ycya hkjh oxrb hmoo
RECIPIENT_EMAIL=m.marci56@yahoo.com
```

## Testing Plan

1. Test email sending with Google SMTP
2. Verify MongoDB storage of contact requests
3. Test frontend form submission
4. Verify error handling
5. Check email delivery to m.marci56@yahoo.com
