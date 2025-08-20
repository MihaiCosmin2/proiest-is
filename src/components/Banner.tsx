import React from "react";
import { Box } from "@mui/material";

const Banner: React.FC = () => {
  return (
    <Box
      component="img"
      src="/images/FB_v003.png" // or whatever file
      alt="Banner"
      sx={{
        width: "100%", // fill horizontally
        height: "auto", // keep aspect ratio
        display: "block", // remove inline gap
        objectFit: "cover", // crop nicely if needed
      }}
    />
  );
};

export default Banner;
