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
# package org.allbinary.logic.visual.transform.data

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface


class TransformHttpRequestDocument(TransformDocumentInterface):
    language = "en"
    local = "US"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "baseNode" not in vars(self): self.baseNode = None
        if "document" not in vars(self): self.document = None

    def __init__(self, *args):
        if len(args) == 2:
            TransformHttpRequestDocument._constructor2(self, *args)
        elif len(args) == 1:
            TransformHttpRequestDocument._constructor1(self, *args)
    

    @java_hints(pageContext="PageContext", weblisketSession="WeblisketSession")
    def _constructor2(self, pageContext, weblisketSession):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.communication.http.AcceptableResponseGenerator import AcceptableResponseGenerator
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        TransformHttpRequestDocument._init_fields(self)
        try:
            contentType = AcceptableResponseGenerator.getInstance().get(pageContext.getRequest())
            self.document = DomDocumentHelper.create()
            contentTypeNode = self.document.createElement(contentType)
            languageTypeNode = self.document.createElement(TransformHttpRequestDocument.language)
            localTypeNode = self.document.createElement(TransformHttpRequestDocument.local)
            self.baseNode = localTypeNode
            languageTypeNode.appendChild(localTypeNode)
            contentTypeNode.appendChild(languageTypeNode)
            self.document.appendChild(contentTypeNode)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.putF(self.log(), self, self.commonStrings.CONSTRUCTOR)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
            raise e
    

    @java_hints(searchRequest="SearchRequest")
    def _constructor1(self, searchRequest):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        TransformHttpRequestDocument._init_fields(self)
        try:
            contentType = searchRequest.getContentType()
            self.document = DomDocumentHelper.create()
            contentTypeNode = self.document.createElement(contentType)
            languageTypeNode = self.document.createElement(TransformHttpRequestDocument.language)
            localTypeNode = self.document.createElement(TransformHttpRequestDocument.local)
            self.baseNode = localTypeNode
            languageTypeNode.appendChild(localTypeNode)
            contentTypeNode.appendChild(languageTypeNode)
            self.document.appendChild(contentTypeNode)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
            raise e
    

    def getBaseNode(self):
        from ab.org.w3c.dom.Node import Node
        return self.baseNode
    

    def getDoc(self):
        from ab.org.w3c.dom.Document import Document
        return self.document
    

    # throws Exception
    def log(self):
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        if self.baseNode is not None:
            stringBuffer.append("BaseNode: ")
            stringBuffer.append(self.baseNode.getNodeName())
        else:
            stringBuffer.append("Log-Error: BaseNode is Null")
        stringBuffer.append("\nDocument: ")
        stringBuffer.append(XmlDocumentHelper.toString(self.document))
        return unicode(stringBuffer)
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.http.AcceptableResponseGenerator import AcceptableResponseGenerator
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


