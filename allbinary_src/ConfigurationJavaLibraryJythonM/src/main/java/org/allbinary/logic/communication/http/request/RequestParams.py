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
# package org.allbinary.logic.communication.http.request

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


#Note: if request is destroyed or messed up this will not work. Use fileRequestParams
class RequestParams(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "map" not in vars(self): self.map = None
        self.KEY = "Key: "
        self.VALUE = " Value: "

    def __init__(self, *args):
        if len(args) == 0:
            RequestParams._constructor0(self, *args)
        elif len(args) == 1:
            RequestParams.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            RequestParams._constructor1_1(self, *args)
        else:
            RequestParams._constructor1_2(self, *args)
    

    def _constructor0(self):
        RequestParams._init_fields(self)
        self.logUtil.putF("New RequestParams Size: 0", self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(request="HttpServletRequest")
    def _constructor1_1(self, request):
        RequestParams._init_fields(self)
        self.map = request.getParameterMap()
        self.logUtil.putF("RequestParams Size: " + unicode(self.getMap().keySet().size()), self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(pageContext="PageContext")
    def _constructor1_2(self, pageContext):
        RequestParams._init_fields(self)
        self.map = pageContext.getRequest().getParameterMap()
        self.logUtil.putF("Request Params Size: " + unicode(self.getMap().keySet().size()), self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(map="Map")
    def setMap(self, map):
        from ab.java.util.Map import Map
        self.map = map
    

    def getMap(self):
        from ab.java.util.Map import Map
        return self.map
    

    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.communication.http.request.RequestData import RequestData
        from ab.org.allbinary.logic.communication.http.request.RequestData import RequestData
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        try:
            node = document.createElement(RequestData.REQUEST)
            stringBuffer = StringMaker()
            keys = self.map.keySet()
            keyArray = keys.toArray()
            size = len(keyArray)
            for i in range(0, size):
                key = keyArray[i]
                values = self.map.get(key)
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(self.KEY)
                stringBuffer.append(key)
                stringBuffer.append(self.VALUE)
                stringBuffer.append(values[0])
                self.logUtil.putF(unicode(stringBuffer), self, "toXmlNode(document)")
                node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j4_1", ModDomHelper.createNameValueNodes)(document, RequestData.PARAMETER, java_new_string(key), java_new_string(values[0])))
            return node
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "toXmlNode(document)", e)
            return None
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        hashMap = StdUtil.getInstance().createHashMap()
        keys = self.map.keySet()
        keyArray = keys.toArray()
        size = len(keyArray)
        stringBuffer = StringMaker()
        for i in range(0, size):
            key = keyArray[i]
            values = self.map.get(key)
            hashMap.put(java_new_string(key), java_new_string(values[0]))
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append("RequestParams: ")
        stringBuffer.append(unicode(self.map))
        stringBuffer.append("\ntoHashMap: ")
        stringBuffer.append(unicode(hashMap))
        self.logUtil.putF(unicode(stringBuffer), self, "toHashMap()")
        return hashMap
# from java.util.HashMap import HashMap
# from java.util.Map import Map
# from java.util.Set import Set
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


