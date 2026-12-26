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
# package org.allbinary.data.tree.dom.document

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class DomDocumentFileHelper(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(xmlFile="AbFile")
    def createDocument(xmlFile):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.w3c.dom.Document import Document
        try:
            return getattr(DomDocumentHelper, "create_j1_1", DomDocumentHelper.create)(AbFileInputStream.createFromAbFile(xmlFile))
        except Exception as e:
            raise e
    

    # throws Exception
    @staticmethod
    @java_hints(file="AbFile", document="Document")
    def save(file, document):
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.w3c.dom.Document import Document
        dataOutputStream = None
        try:
            copyTransformerFactory = TransformerFactory.newInstance()
            copyTransformer = copyTransformerFactory.newTransformer()
            domSource = DOMSource(document)
            if java_predicate(file, "isFile"):
                file.delete()
            file.createNewFile()
            dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(file)
            streamResult = StreamResult(dataOutputStream)
            copyTransformer.transform(domSource, streamResult)
            dataOutputStream.flush()
        except Exception as e:
            raise e
        finally:
            StreamUtil.getInstance().close(dataOutputStream)
# from javax.xml.transform.Transformer import Transformer
# from javax.xml.transform.TransformerFactory import TransformerFactory
# from javax.xml.transform.dom.DOMSource import DOMSource
# from javax.xml.transform.stream.StreamResult import StreamResult
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.w3c.dom.Document import Document


