import { useState } from "react";
import {
  Container,
  Typography,
  Card,
  CardContent,
  Button,
  CircularProgress,
  Snackbar,
  Alert,
} from "@mui/material";
import { createTicket, confirmTicketPayment } from "../api/tickets";

export default function TicketsPage() {
  const [loading, setLoading] = useState(false);
  const [successMsg, setSuccessMsg] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const handleBuy = async (type: string) => {
    try {
      setLoading(true);
      setErrorMsg(null);
      setSuccessMsg(null);

      // Step 1: Create a mock ticket
      const newTicket = await createTicket(type);

      // Step 2: Immediately confirm (mock payment success)
      await confirmTicketPayment(newTicket.ticket_code);

      // Step 3: Notify user
      setSuccessMsg(`Ticket for ${type} successfully created!`);
    } catch (err: any) {
      console.error("Purchase error:", err);
      setErrorMsg(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container sx={{ py: 4 }}>
      <Typography variant="h3" gutterBottom>
        Tickets
      </Typography>

      {loading && <CircularProgress sx={{ mb: 2 }} />}

      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Typography variant="h5">1-Day Pass</Typography>
          <Typography variant="body2" gutterBottom>
            Access for one day of the festival.
          </Typography>
          <Button
            variant="contained"
            color="secondary"
            onClick={() => handleBuy("1-Day Pass")}
            disabled={loading}
          >
            Buy Now
          </Button>
        </CardContent>
      </Card>

      <Card>
        <CardContent>
          <Typography variant="h5">Full Festival Pass</Typography>
          <Typography variant="body2" gutterBottom>
            Access for the entire event (2 days).
          </Typography>
          <Button
            variant="contained"
            color="secondary"
            onClick={() => handleBuy("Full Festival Pass")}
            disabled={loading}
          >
            Buy Now
          </Button>
        </CardContent>
      </Card>

      <Snackbar
        open={!!successMsg}
        autoHideDuration={4000}
        onClose={() => setSuccessMsg(null)}
      >
        <Alert onClose={() => setSuccessMsg(null)} severity="success">
          {successMsg}
        </Alert>
      </Snackbar>

      <Snackbar
        open={!!errorMsg}
        autoHideDuration={4000}
        onClose={() => setErrorMsg(null)}
      >
        <Alert onClose={() => setErrorMsg(null)} severity="error">
          {errorMsg}
        </Alert>
      </Snackbar>
    </Container>
  );
}
