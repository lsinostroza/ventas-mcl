class MCC_NumeroReferencia:
    def __init__(self, FolioDocumento, DocumentoImagen):

        self.FolioDocumento = FolioDocumento
        self.DocumentoImagen = DocumentoImagen

    def to_dict(self):
        return {
            "FolioDocumento": self.FolioDocumento,
            "DocumentoImagen": self.DocumentoImagen
        }
    


