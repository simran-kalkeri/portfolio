// Simran's favourite books for the "What I read" shelf. Add one line per book and its spine appears:
//   { title: "Book title", author: "Author name" },
// While the list is empty the shelf shows empty, dashed spines.
export type FavouriteBook = { title: string; author: string };

export const readingList: FavouriteBook[] = [];
