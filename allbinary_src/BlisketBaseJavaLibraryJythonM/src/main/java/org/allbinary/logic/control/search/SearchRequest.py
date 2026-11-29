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
# package org.allbinary.logic.control.search

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.business.context.AbContext import AbContext


@java_inherited_overloads
class SearchRequest(AbContext):
    def _java_defaults(self):
        vars(self).setdefault("xslFile", None)
        vars(self).setdefault("pageName", None)
        vars(self).setdefault("contentType", None)
        vars(self).setdefault("searchParams", None)
        vars(self).setdefault("storeFront", None)

    def _init_fields(self):
        if "xslFile" not in vars(self): self.xslFile = None
        if "pageName" not in vars(self): self.pageName = None
        if "contentType" not in vars(self): self.contentType = None
        if "searchParams" not in vars(self): self.searchParams = None
        if "storeFront" not in vars(self): self.storeFront = None
    

    def __init__(self, storeFront, searchParams, xslFile, contentType, propertiesHashMap, pageContext):
        SearchRequest._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        super(SearchRequest, self).__init__(propertiesHashMap, pageContext)
        SearchRequest._init_fields(self)
        self.storeFront = storeFront
        self.searchParams = searchParams
        self.xslFile = xslFile
        self.pageName = self.pageName
        self.contentType = contentType
    

    def setStoreFront(self, storeFront):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        self.storeFront = storeFront
    

    def setParams(self, searchParams):
        self.searchParams = searchParams
    

    def setXslFile(self, value):
        self.xslFile = value
    

    def setFileBaseName(self, value):
        self.pageName = value
    

    def setContentType(self, value):
        self.contentType = value
    

    def getStoreFront(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        return self.storeFront
    

    def getParams(self):
        return self.searchParams
    

    def getXslFile(self):
        return self.xslFile
    

    def getFileBaseName(self):
        return self.pageName
    

    def getContentType(self):
        return self.contentType
    

    # throws Exception
    def getFileBaseNameNode(self, document):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return ModDomHelper.createNameValueNodes(document, SearchData.FILENAME, self.getFileBaseName())
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


