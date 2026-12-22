export type FlashcardSwipeDirection = -1 | 0 | 1;

const MIN_SWIPE_DISTANCE = 56;
const MIN_FLICK_SPEED = 650;
const MIN_FLICK_DISTANCE = 20;
const HORIZONTAL_INTENT_RATIO = 1.15;

/** Classify a horizontal gesture; positive means next, negative means previous. */
export function getFlashcardSwipeDirection(deltaX: number, deltaY: number, velocityX = 0): FlashcardSwipeDirection {
  if (![deltaX, deltaY, velocityX].every(Number.isFinite)) return 0;
  if (Math.abs(deltaX) <= Math.abs(deltaY) * HORIZONTAL_INTENT_RATIO) return 0;

  const travelledFarEnough = Math.abs(deltaX) >= MIN_SWIPE_DISTANCE;
  const flickedFastEnough = Math.abs(deltaX) >= MIN_FLICK_DISTANCE && Math.abs(velocityX) >= MIN_FLICK_SPEED;
  if (!travelledFarEnough && !flickedFastEnough) return 0;

  const directionSource = travelledFarEnough ? deltaX : velocityX;
  return directionSource < 0 ? 1 : -1;
}
