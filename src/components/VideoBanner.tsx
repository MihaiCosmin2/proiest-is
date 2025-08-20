import { Box } from "@mui/material";

export default function VideoBanner() {
  return (
    <Box
      sx={{
        width: "100%",
        display: "flex",
        justifyContent: "center",
        py: 2,
        bgcolor: "black",
      }}
    >
      <Box
        sx={{
          width: "100%",
          maxWidth: 1200,
          aspectRatio: "16 / 9",
          position: "relative",
          bgcolor: "black",
        }}
      >
        <Box
          component="video"
          autoPlay
          muted
          loop
          playsInline
          sx={{
            position: "absolute",
            inset: 0,
            width: "100%",
            height: "100%",
            objectFit: "contain", // shows *entire* video, may leave black bars
            display: "block",
          }}
        >
          <source src="/video/PROMO_RFF_2025_02.mp4" type="video/mp4" />
          Your browser does not support the video tag.
        </Box>
      </Box>
    </Box>
  );
}
