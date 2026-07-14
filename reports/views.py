import io
from django.http import FileResponse, Http404
from django.shortcuts import redirect
from django.conf import settings
from core.models import Product
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def export_products_pdf(request):
    # Guard clause: If reports module is disabled in settings, return 404
    if not getattr(settings, 'ENABLE_REPORTS', False):
        raise Http404("El módulo de reportes está deshabilitado en esta variante de producto.")

    # Create a file-like buffer to receive PDF data
    buffer = io.BytesIO()

    # Create the PDF object
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=letter,
        rightMargin=40, 
        leftMargin=40,
        topMargin=40, 
        bottomMargin=40
    )

    # Container for flowables
    story = []

    # Setup styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor('#0f172a'),
        spaceAfter=8
    )
    
    subtitle_style = ParagraphStyle(
        'SubtitleStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=20
    )

    cell_style = ParagraphStyle(
        'CellStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#334155')
    )

    header_cell_style = ParagraphStyle(
        'HeaderCellStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=colors.white
    )

    # Document Header
    product_name = getattr(settings, 'ACTIVE_PRODUCT', {}).get('NAME', 'Línea de Productos')
    story.append(Paragraph("Reporte de Catálogo de Productos", title_style))
    story.append(Paragraph(f"Variante Activa: {product_name} | Generado por el módulo opcional de reportes (SPL)", subtitle_style))
    story.append(Spacer(1, 10))

    # Fetch products from database
    products = Product.objects.all()

    # Table data
    data = [
        [
            Paragraph("<b>ID</b>", header_cell_style), 
            Paragraph("<b>Nombre</b>", header_cell_style), 
            Paragraph("<b>Descripción</b>", header_cell_style), 
            Paragraph("<b>Precio</b>", header_cell_style)
        ]
    ]

    for p in products:
        data.append([
            Paragraph(str(p.id), cell_style),
            Paragraph(p.name, cell_style),
            Paragraph(p.description, cell_style),
            Paragraph(f"${p.price:.2f}", cell_style)
        ])

    # Table Styling
    col_widths = [40, 130, 260, 80]
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#6366f1')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,0), 6),
        ('TOPPADDING', (0,0), (-1,0), 6),
        ('BOTTOMPADDING', (0,1), (-1,-1), 6),
        ('TOPPADDING', (0,1), (-1,-1), 6),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ]))

    story.append(t)

    # Build PDF
    doc.build(story)

    # Return PDF from buffer
    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename='reporte_catalogo.pdf')
