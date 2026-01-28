import express from 'express';
import Suggestion from '../models/Suggestion.js';

const router = express.Router();

// Create a new suggestion
router.post('/', async (req, res) => {
  try {
    const { user, message } = req.body;
    if (!user || !message) {
      return res.status(400).json({ error: 'Missing fields' });
    }

    const newSuggestion = new Suggestion({ user, message });
    await newSuggestion.save();
    console.log('✅ Suggestion saved:', newSuggestion);
    res.status(201).json({ success: true });
  } catch (err) {
    console.error('❌ Failed to save suggestion:', err);
    res.status(500).json({ error: 'Server error' });
  }
});

// Get all suggestions
router.get('/', async (req, res) => {
  try {
    const suggestions = await Suggestion.find().sort({ timestamp: -1 });
    res.json(suggestions);
  } catch (err) {
    console.error('❌ Failed to fetch suggestions:', err);
    res.status(500).json({ error: 'Server error' });
  }
});

// Delete a suggestion by ID
router.delete('/:id', async (req, res) => {
  try {
    await Suggestion.findByIdAndDelete(req.params.id);
    res.json({ success: true });
  } catch (err) {
    console.error('❌ Failed to delete suggestion:', err);
    res.status(500).json({ error: 'Delete failed' });
  }
});

export default router;
