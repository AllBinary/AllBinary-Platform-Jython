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
# package org.allbinary.logic.control.workflow.request

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar


class BasicWorkFlow(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "workFlowDoc" not in vars(self): self.workFlowDoc = None
        if "workFlowName" not in vars(self): self.workFlowName = None
        if "storeName" not in vars(self): self.storeName = None

    def __init__(self, *args):
        if len(args) == 0:
            BasicWorkFlow._constructor0(self, *args)
        elif len(args) == 2:
            BasicWorkFlow._constructor2(self, *args)
        elif len(args) == 1:
            BasicWorkFlow._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Node import Node
        BasicWorkFlow._init_fields(self)
        self.workFlowName = StringUtil.getInstance().EMPTY_STRING
        self.workFlowDoc = DomDocumentHelper.create()
        workFlowNode = self.workFlowDoc.createElement(WorkFlowData.getInstance().WORKFLOW)
        self.workFlowDoc.appendChild(workFlowNode)
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def _constructor2(self, hashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
        BasicWorkFlow._init_fields(self)
        weblisketSession = WeblisketSession(hashMap, pageContext)
        self.storeName = weblisketSession.getStoreName()
        requestHashMap = RequestParams(pageContext).toHashMap()
        self.workFlowName = requestHashMap.get(WorkFlowData.getInstance().NAME)
        self.workFlowDoc = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(requestHashMap.get(WorkFlowData.getInstance().DATA))
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
        BasicWorkFlow._init_fields(self)
        self.workFlowName = hashMap.get(WorkFlowData.getInstance().NAME)
        self.storeName = hashMap.get(StoreFrontData.getInstance().NAME)
        self.workFlowDoc = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(hashMap.get(WorkFlowData.getInstance().DATA))
    

    def getName(self):
        return self.workFlowName
    

    def getStoreName(self):
        return self.storeName
    

    def getKey(self):
        return self.getName()
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        values = BasicArrayListD()
        values.add(self.workFlowName)
        values.add(self.storeName)
        values.add(XmlDocumentHelper.toString(self.workFlowDoc))
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        values.add(time)
        values.add(time)
        return values
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(WorkFlowData.getInstance().NAME, self.workFlowName)
        hashMap.put(StoreFrontData.getInstance().NAME, self.storeName)
        hashMap.put(WorkFlowData.getInstance().DATA, XmlDocumentHelper.toString(self.workFlowDoc))
        calendar = Calendar.getInstance()
        time = java_new_string(unicode(int(calendar.getTimeInMillis())))
        hashMap.put(EntryData.getInstance().LASTMODIFIED, time)
        return hashMap
    

    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            hashMap = self.toHashMap()
            keySet = hashMap.keySet()
            node = document.createElement(WorkFlowData.getInstance().WORKFLOW)
            nameArray = keySet.toArray()
            size = len(nameArray)
            for index in range(0, size):
                name = nameArray[index]
                value = hashMap.get(name)
                node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, name, value))
            return node
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "toXmlNode()", e)
            return None
    

    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return self.workFlowDoc
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "toXmlDoc()", e)
            return None
    

    def isValid(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            returnBoolean = True
            if self.workFlowName is None:
                returnBoolean = False
            return returnBoolean
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to validate", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            if self.workFlowName is None:
                stringBuffer.append("No WorkFlow name specified.")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Getting Validation Info"
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


