# Data Model: Physical AI and Humanoid Robotics Book

## Entities

### Book
- **Fields**: title, description, author, publication_date, version, language
- **Relationships**: Contains many Chapters
- **Validation**: Title and description are required; version follows semantic versioning

### Chapter
- **Fields**: id, title, description, position, learning_objectives, prerequisites, estimated_duration
- **Relationships**: Belongs to one Book; Contains many Lessons
- **Validation**: Title, position, and description are required; position must be unique per Book

### Lesson
- **Fields**: id, title, content, position, duration, difficulty_level, learning_objectives
- **Relationships**: Belongs to one Chapter
- **Validation**: Title, content, and position are required; difficulty_level must be one of: beginner, intermediate, advanced

### Code Example
- **Fields**: id, title, description, code_snippet, language, download_url, chapter_id, lesson_id
- **Relationships**: Belongs to one Lesson; Associated with one Chapter
- **Validation**: Title, code_snippet, and language are required

### Media Asset
- **Fields**: id, title, type, file_path, description, alt_text, lesson_id
- **Relationships**: Belongs to one Lesson
- **Validation**: Title, type, and file_path are required; type must be one of: image, video, diagram

### Hands-on Exercise
- **Fields**: id, title, description, requirements, step_by_step_guide, expected_outcome, hints, chapter_id, lesson_id  
- **Relationships**: Belongs to one Lesson; Associated with one Chapter
- **Validation**: Title, description, and step_by_step_guide are required

## State Transitions

### Chapter Status
- Draft → In Review → Published
- Transitions: Can only publish chapters that have at least 3 lessons completed

### Lesson Status
- Planned → Written → Reviewed → Approved → Integrated
- Transitions: Must pass review before moving to approved; only approved lessons can be integrated into the site

## Relationships

1. Book → Chapters (One-to-Many)
2. Chapter → Lessons (One-to-Many)
3. Chapter → Code Examples (One-to-Many)
4. Chapter → Media Assets (One-to-Many)
5. Lesson → Code Examples (One-to-Many)
6. Lesson → Media Assets (One-to-Many)
7. Lesson → Hands-on Exercises (One-to-Many)