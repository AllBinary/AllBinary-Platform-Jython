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
# package org.allbinary.business.context.configuration

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.data.tree.dom.document.mapping.DomDocumentMappingInterface import DomDocumentMappingInterface


class ContextConfigurationDomDocumentMapping(DomDocumentMappingInterface):

    def _init_fields(self):
        if "contextConfigurationInterface" not in vars(self): self.contextConfigurationInterface = None
    

    def __init__(self, contextConfigurationInterface):
        ContextConfigurationDomDocumentMapping._init_fields(self)
        self.contextConfigurationInterface = contextConfigurationInterface
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.allbinary.business.context.configuration.ContextConfigurationView import ContextConfigurationView
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        document = DomDocumentHelper.create()
        node = ContextConfigurationView(self.contextConfigurationInterface).toXmlNode(document)
        document.appendChild(node)
        return document
    

    # throws Exception
    def toDomDocumentString(self):
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        return XmlDocumentHelper.toString(self.toXmlDoc())
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


