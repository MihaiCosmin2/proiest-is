// frontend/src/api/tickets.ts
import { apiFetch } from "./apiClient";

// export async function createTicket(type: string) {
//   const ticketData = {
//     event_name: "RFF Festival 2025",     // required by backend
//     ticket_type: type,                   // comes from button click
//     date: new Date().toISOString(),      // required datetime
//     price: type === "Full Festival Pass" ? 100.0 : 60.0, // mock pricing
//   };

//   try {
//     const res = await apiFetch("/api/tickets/create", {
//       method: "POST",
//       body: JSON.stringify(ticketData),
//     });

//     // Handle server errors properly
//     if (!res.ok) {
//       const errorText = await res.text().catch(() => "Unknown error");
//       throw new Error(`Failed to create ticket: ${res.status} ${errorText}`);
//     }

//     // Only parse once
//     const data = await res.json();
//     console.log("Ticket created:", data);
//     return data;
//   } catch (err) {
//     console.error("Ticket creation failed:", err);
//     throw err;
//   }
// }

export async function createTicket(type: string) {
  const ticketData = {
    event_name: "RFF Festival 2025",
    ticket_type: type,
    date: new Date().toISOString(),
    price: type === "Full Festival Pass" ? 100.0 : 60.0,
  };

  try {
    // apiFetch already throws on non-200 and returns parsed JSON
    const data = await apiFetch("/api/tickets/create", {
      method: "POST",
      body: JSON.stringify(ticketData),
    });

    console.log("Ticket created:", data);
    return data;
  } catch (err) {
    console.error("Ticket creation failed:", err);
    throw err;
  }
}



export async function confirmTicketPayment(ticketCode: string) {
  const res = await apiFetch(`/api/tickets/confirm-payment/${ticketCode}`, {
    method: "POST",
  });
  if (!res.ok) throw new Error("Failed to confirm payment");
  return await res.json();
}


export async function getMyTickets() {
  const res = await apiFetch("/api/tickets/me");
  if (!res.ok) throw new Error("Failed to fetch tickets");
  return await res.json();
}