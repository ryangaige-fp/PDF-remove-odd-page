# PDF Odd Page Remover



**Version 2.1 | Windows Desktop Application**



PDF Odd Page Remover is a lightweight, standalone desktop utility designed to quickly remove odd-numbered pages from PDF documents while preserving the original order of all even-numbered pages.



Built with Python, the application provides a simple drag-and-drop interface that eliminates the need for manually deleting pages or using expensive PDF editing software.



## Features



- Automatically removes odd-numbered pages (1, 3, 5, 7, etc.).

- Preserves even-numbered pages in their original order.

- Supports PDF documents with no hard-coded page count limit.

- Processes both small and large PDF documents.

- Simple, user-friendly drag-and-drop interface.

- Built-in PDF file browser.

- Real-time processing progress bar and percentage indicator.

- Background processing to keep the interface responsive.

- Automatically replaces the original PDF upon successful processing.

- Quick access to the processed file's folder.

- Built-in error handling and processing notifications.

- Completely offline processing with no file uploads or internet connection required.

- Can be compiled into a standalone Windows executable.



## How It Works



The application reads the selected PDF document, removes all odd-numbered pages, and retains the even-numbered pages.



| Original Document | Processed Document |

|-------------------|--------------------|

| 10 pages          | 5 pages            |

| 100 pages         | 50 pages           |

| 1,000 pages       | 500 pages          |

| 10,000 pages      | 5,000 pages        |

| 100,000 pages     | 50,000 pages       |



There is no hard-coded maximum page count. Processing time and capacity depend on document complexity, available system memory, and storage. The examples above illustrate page removal behavior, not benchmarked performance.



> **Important:** The application replaces the original PDF. Always keep a backup if you need to retain the original document.



## Installation



### Requirements



- Windows 10 or Windows 11

- Python 3.x

- pip

- Git (optional)



### Clone the Repository



```bash

git clone https://github.com/ryangaige-fp/PDF-remove-odd-page.git

cd PDF-remove-odd-page

```



### Install Dependencies



```bash

py -m pip install pypdf tkinterdnd2

```



### Run the Application



```bash

py remove_odd.py

```



## Usage



1. Launch PDF Odd Page Remover.

2. Drag and drop a PDF into the application or click **Choose PDF**.

3. Processing begins automatically.

4. Monitor the progress bar until processing is complete.

5. Click **Open Output Folder** to locate the processed PDF.



## Build a Standalone Windows Executable



Install PyInstaller:



```bash

py -m pip install pyinstaller

```



Build the application:



```bash

py -m PyInstaller --clean --onedir --noconsole --name remove_odd --icon icon.ico remove_odd.py

```



The compiled executable will be available at:



```text

dist\remove_odd\remove_odd.exe

```



The folder-based application can run on compatible Windows computers without requiring a separate Python installation.

**Important:** If you move or distribute the application, copy the entire `dist\remove_odd` folder, including the `_internal` directory and all supporting files. Do not move `remove_odd.exe` by itself.



## Technologies



| Technology | Purpose |

|------------|---------|

| Python | Core application logic |

| pypdf | PDF reading, filtering, and writing |

| Tkinter | Desktop graphical interface |

| TkinterDnD2 | Drag-and-drop functionality |

| PyInstaller | Standalone executable packaging |



## Privacy and Security



All PDF processing is performed locally on your computer.



- No internet connection required for processing.

- No external API dependencies.

- No cloud processing.

- No document uploads.

- No user data collection.

- No account or subscription required.



## Version History



### V2.1



- Improved graphical user interface.

- Increased window size for better status visibility.

- Integrated progress tracking.

- Background PDF processing.

- Improved file selection and drag-and-drop functionality.

- Processing status and error notifications.

- Preserved original odd-page removal functionality.



## License



See the repository for licensing information.


