from tabulate import tabulate

def format_output(photos, format_type='raw'):
    """
    Formats the output of photos according to the specified type.
    """
    if format_type.lower() == 'table':
        # Convert to list of dictionaries
        photos_list = []
        for photo in photos:
            photo_dict = dict(photo)
            # Format the download date
            if photo_dict['download_date']:
                photo_dict['download_date'] = photo_dict['download_date'].split(' ')[0]
            else:
                photo_dict['download_date'] = 'N/A'
            photos_list.append(photo_dict)
        
        # Create table with data
        headers = ['ID', 'User ID', 'Filename', 'Base URL', 'Download Date', 'Downloaded', 'Error']
        table_data = [
            [p['id'], p['user_id'], p['filename'], p['base_url'][:30] + '...', 
             p['download_date'], 'Yes' if p['downloaded'] else 'No', 'Yes' if p['error'] else 'No']
            for p in photos_list
        ]
        return tabulate(table_data, headers=headers, tablefmt='grid')
    else:
        # Raw format (default)
        result = []
        for photo in photos:
            photo_dict = dict(photo)
            result.append(f"ID: {photo_dict['id']}, Filename: {photo_dict['filename']}, Downloaded: {photo_dict['downloaded']}")
        return '\n'.join(result)

def handle_list(photos, format_type='raw', order='asc'):
    """
    Handles the photo listing command.
    """
    if not photos:
        return "No photos found."
    
    # Order photos as specified
    if order.lower() == 'desc':
        # For descending order, assume it's already ordered from the database
        pass
    
    output = format_output(photos, format_type)
    return output