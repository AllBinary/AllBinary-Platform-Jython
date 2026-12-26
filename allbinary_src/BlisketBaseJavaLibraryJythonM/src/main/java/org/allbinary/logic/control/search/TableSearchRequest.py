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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class TableSearchRequest(object):

    def _init_fields(self):
        if "xslFile" not in vars(self): self.xslFile = None
        if "pageName" not in vars(self): self.pageName = None
        if "contentType" not in vars(self): self.contentType = None
        if "keywords" not in vars(self): self.keywords = None
        if "searchParams" not in vars(self): self.searchParams = None
    

    @java_hints(keywords="str", searchParams="SearchParams", xslFile="str", contentType="str")
    def __init__(self, keywords, searchParams, xslFile, contentType):
        TableSearchRequest._init_fields(self)
        self.keywords = keywords
        self.searchParams = searchParams
        self.xslFile = xslFile
        self.pageName = self.pageName
        self.contentType = contentType
    

    @java_hints(value="str")
    def setKeywords(self, value):
        self.keywords = value
    

    @java_hints(searchParams="SearchParams")
    def setParams(self, searchParams):
        self.searchParams = searchParams
    

    @java_hints(value="str")
    def setXslFile(self, value):
        self.xslFile = value
    

    @java_hints(value="str")
    def setFileBaseName(self, value):
        self.pageName = value
    

    @java_hints(value="str")
    def setContentType(self, value):
        self.contentType = value
    

    def getKeywords(self):
        return self.keywords
    

    def getParams(self):
        return self.searchParams
    

    # throws Exception
    def getXslFile(self):
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        path = (_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (_js if [_js for _js in (FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH,)][0] is not None else "null") + (self.xslFile if self.xslFile is not None else "null")
        return path
    

    def getFileBaseName(self):
        return self.pageName
    

    def getContentType(self):
        return self.contentType
    

    # throws Exception
    @java_hints(document="Document")
    def getFileBaseNameNode(self, document):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, SearchData.FILENAME, self.getFileBaseName())
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


