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
# package org.allbinary.globals

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class UrlGlobalsView(DomNodeInterface):
    

    def __init__(self):
        pass
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.globals.UrlGlobalsData import UrlGlobalsData
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.globals.UrlGlobalsData import UrlGlobalsData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(UrlGlobalsData.WEBAPPPATH, URLGLOBALS.getWebappPath())
        node = ModDomHelper.createNameValueNodes(document, UrlGlobalsData.NAME, hashMap)
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


