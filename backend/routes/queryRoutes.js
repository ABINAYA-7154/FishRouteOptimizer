import express from 'express';
import Query from '../models/Query.js'; // ⬅️ corrected file name from queryModel.js

const router = express.Router();

router.post('/', async (req, res) => {
  try {
    const { user, location = "unspecified", weather = {} } = req.body;
    const query = new Query({ user, location, weather });
    await query.save();
    res.status(201).json({ message: 'Query saved successfully.' });
  } catch (err) {
    console.error('Query save failed:', err.message);
    res.status(500).json({ error: 'Failed to save query.' });
  }
});

export default router;
