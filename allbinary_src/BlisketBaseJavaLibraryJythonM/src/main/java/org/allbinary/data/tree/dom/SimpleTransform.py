# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.data.tree.dom

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class SimpleTransform(object):

    def _init_fields(self):
        if "xsltFilePath" not in vars(self): self.xsltFilePath = None
        if "dataFilePath" not in vars(self): self.dataFilePath = None
    

    @java_hints(xsltFilePath="AbPath", dataFilePath="AbPath")
    def __init__(self, xsltFilePath, dataFilePath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        SimpleTransform._init_fields(self)
        self.xsltFilePath = xsltFilePath
        self.dataFilePath = dataFilePath
    

    # throws Exception
    def transform(self):
        from ab.org.allbinary.data.tree.dom.XslHelper import XslHelper
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.w3c.dom.Document import Document
        inputStream = AbFileLocalInputStream(AbFile.createAbFileFromAbPath(self.xsltFilePath))
        document = getattr(DomDocumentHelper, "create_j1_1", DomDocumentHelper.create)(AbFileLocalInputStream(AbFile.createAbFileFromAbPath(self.dataFilePath)))
        result = XslHelper.getInstance().translate(StreamSource(inputStream), StreamSource(StringBufferInputStream(XmlDocumentHelper.toString(document))))
        return result
# from java.io.StringBufferInputStream import StringBufferInputStream
# from javax.xml.transform.stream.StreamSource import StreamSource
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.w3c.dom.Document import Document


