// Clear old tokens and login script
console.log("Clearing old authentication tokens...");

// Clear all auth-related items from localStorage
localStorage.removeItem("token");
localStorage.removeItem("linkedin_access_token");
localStorage.removeItem("linkedin_member_urn");

console.log("Old tokens cleared. Please refresh the page and login again.");

// Optional: Show a message to the user
alert("Authentication tokens have been cleared. Please refresh the page and login again.");