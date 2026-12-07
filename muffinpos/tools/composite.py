"""Place a REAL MuffinPOS screenshot onto a device screen in a real photo (perspective warp + photo-matched light)."""
import cv2, numpy as np
from PIL import Image, ImageFilter, ImageDraw


def place_screen(photo, screenshot, quad, darken=0.86, warm=(1.04, 1.0, 0.94), glare=0.10, soften=0.6):
    """photo: PIL RGB; screenshot: PIL RGB; quad: [TL, TR, BR, BL] screen corners in photo pixels."""
    P = np.array(photo).astype(np.float32)
    S = np.array(screenshot.convert("RGB")).astype(np.float32)
    h, w = S.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    dst = np.float32(quad)
    M = cv2.getPerspectiveTransform(src, dst)
    H, W = P.shape[:2]
    warped = cv2.warpPerspective(S, M, (W, H), flags=cv2.INTER_AREA)
    mask = cv2.warpPerspective(np.ones((h, w), np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    # light matching: slight darken + warm cast like the photo, plus a soft diagonal glare
    warped *= darken
    warped[..., 0] *= warm[0]; warped[..., 1] *= warm[1]; warped[..., 2] *= warm[2]
    gl = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    gl = np.clip(1 - np.abs((xx / w + yy / h) - 0.55) * 3.2, 0, 1) * glare * 255
    glw = cv2.warpPerspective(gl, M, (W, H))
    warped += glw[..., None]
    if soften:
        warped = cv2.GaussianBlur(warped, (0, 0), soften)
    out = P * (1 - mask[..., None]) + np.clip(warped, 0, 255) * mask[..., None]
    return Image.fromarray(out.astype(np.uint8))


def patch_out(photo, box, sample_from):
    """Cover a small third-party label by cloning a nearby patch (box and sample_from: x0,y0,x1,y1 same size)."""
    p = photo.crop(sample_from).filter(ImageFilter.GaussianBlur(2))
    m = Image.new("L", p.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([3, 3, p.size[0] - 3, p.size[1] - 3], 8, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(4))
    photo.paste(p, box[:2], m)
    return photo
