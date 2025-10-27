"use strict";

// Example handler file for Serverless Email API
// Contains both hello (test) and send (email) endpoints

module.exports.hello = async (event) => {
  return {
    statusCode: 200,
    body: JSON.stringify({
      message: "Hello from Serverless Email API 👋",
      timestamp: new Date().toISOString(),
    }),
  };
};

// Dummy send email function — for now, it just logs the email details
module.exports.send = async (event) => {
  try {
    // Parse incoming JSON body
    const body = JSON.parse(event.body);
    const { to, subject, body: message } = body;

    if (!to || !subject || !message) {
      return {
        statusCode: 400,
        body: JSON.stringify({ error: "Missing 'to', 'subject', or 'body' field" }),
      };
    }

    // Just printing details for now (replace later with actual mail service)
    console.log("📧 Sending Email...");
    console.log("To:", to);
    console.log("Subject:", subject);
    console.log("Message:", message);

    // Return mock success response
    return {
      statusCode: 200,
      body: JSON.stringify({
        message: "✅ Email sent successfully (mock mode)",
        details: { to, subject },
      }),
    };
  } catch (error) {
    console.error("Error sending email:", error);
    return {
      statusCode: 500,
      body: JSON.stringify({
        error: "Internal Server Error",
        details: error.message,
      }),
    };
  }
};
