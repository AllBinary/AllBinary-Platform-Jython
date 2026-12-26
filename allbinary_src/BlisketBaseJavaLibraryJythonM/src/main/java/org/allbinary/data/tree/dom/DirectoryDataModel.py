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
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class DirectoryDataModel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DomNodeInterface, TransformInterface))

    def _init_fields(self):
        if "fileBasicArrayList" not in vars(self): self.fileBasicArrayList = None
        if "transformDocumentInterface" not in vars(self): self.transformDocumentInterface = None
        self.NO_TYPE = 0
    

    @java_hints(file="AbFile")
    def __init__(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentFactory import TransformDocumentFactory
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        DirectoryDataModel._init_fields(self)
        self.fileBasicArrayList = Directory.getInstance().search(file)
        self.transformDocumentInterface = TransformDocumentFactory.getInstance()
    

    def getTypeId(self):
        return self.NO_TYPE
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return None
    

    @java_hints(transformDocumentInterface="TransformDocumentInterface")
    def setTransformDocumentInterface(self, transformDocumentInterface):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        self.transformDocumentInterface = transformDocumentInterface
    

    def getTransformDocumentInterface(self):
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        return self.transformDocumentInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.data.tree.dom.FileDomDataModel import FileDomDataModel
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        dirNode = document.createElement("dir")
        size = self.fileBasicArrayList.size()
        nextFile = None
        fileNode = None
        for index in range(0, size):
            nextFile = self.fileBasicArrayList.get(index)
            fileNode = FileDomDataModel(nextFile).toXmlNode(document)
            dirNode.appendChild(fileNode)
        return dirNode
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return self.getTransformDocumentInterface().getDoc()
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Node import Node
        node = self.toXmlNode(self.getTransformDocumentInterface().getDoc())
        self.getTransformDocumentInterface().getBaseNode().appendChild(node)
        return XmlDocumentHelper.toString(self.getTransformDocumentInterface().getDoc())
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.visual.transform.data.TransformDocumentFactory import TransformDocumentFactory
# from org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


