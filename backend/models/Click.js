const mongoose = require("mongoose");

const ClickSchema = new mongoose.Schema({

  ip: String,
  app: Number,
  device: String,
  os: String,
  channel: Number,
  click_time: String,

  fraud_prediction: Number,

  reason: {
    type: [String],
    default: []
  },

  // ✅ ADD THIS FIELD
  status: {
    type: String,
    enum: ["SERVING", "FRAUD", "BLOCKED"],
    default: "SERVING"
  }

}, {
  timestamps: true
});

module.exports = mongoose.model("Click", ClickSchema);