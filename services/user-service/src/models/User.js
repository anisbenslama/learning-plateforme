const mongoose = require('mongoose');

const userSchema = new mongoose.Schema({
    email: { type: String, required: true, unique: true },
    password: { type: String, required: true },
    name: { type: String, required: true },
    role: { type: String, enum: ['student', 'instructor', 'admin'], default: 'student' },
    profile: {
        avatar: String,
        bio: String,
        enrolled_courses: [Number],
        completed_courses: [Number]
    },
    created_at: { type: Date, default: Date.now }
});

module.exports = mongoose.model('User', userSchema);
