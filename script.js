const photos = document.querySelectorAll(
    ".photo-gallery img, .seoul-gallery img, .postcard-gallery img, .photo-row img, .landscape-feature img, .color-polaroid img, .journal-photo img, .journal-caption img"
);

const lightbox = document.querySelector("#lightbox");

const lightboxImage = document.querySelector("#lightbox-image");

const closeButton = document.querySelector("#close-lightbox");

photos.forEach(photo => {
    photo.addEventListener("click", () => {
        lightboxImage.src = photo.src;
        lightboxImage.alt = photo.alt;
        lightbox.showModal();
    });
});

closeButton.addEventListener("click", () => {
    lightbox.close();
});