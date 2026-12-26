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
# package org.allbinary.business.user

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class UserDomNode(DomNodeInterface):

    def _init_fields(self):
        if "dataMappingInterface" not in vars(self): self.dataMappingInterface = None
    

    @java_hints(dataMappingInterface="TableMappingInterface")
    def __init__(self, dataMappingInterface):
        from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
        UserDomNode._init_fields(self)
        self.dataMappingInterface = dataMappingInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.org.allbinary.business.user.UserData import UserData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        hashMap = self.dataMappingInterface.toHashMap()
        hashMap.put(EntryData.getInstance().LASTMODIFIED, EMPTY_STRING)
        hashMap.put(EntryData.getInstance().ENCRYPTION, EMPTY_STRING)
        hashMap.put(UserData.PASSWORD, EMPTY_STRING)
        return getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, UserData.NAME, hashMap)
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    # throws Exception
    def view(self):
        return None
# from java.util.HashMap import HashMap
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


