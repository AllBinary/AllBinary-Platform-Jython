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
# package org.allbinary.graphics.j2me.workarea

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class WorkAreaDom(object):
    WORKAREA = "workArea"
    NAME = "name"
    FRAMES = "frames"

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "canvasNodeList" not in vars(self): self.canvasNodeList = None
    

    @java_hints(document="Document")
    def __init__(self, document):
        from ab.org.allbinary.dom.DomHelper import DomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        WorkAreaDom._init_fields(self)
        workAreaNodeList = document.getElementsByTagName(WorkAreaDom.WORKAREA)
        if workAreaNodeList is not None:
            numberOfworkAreas = workAreaNodeList.getLength()
            if numberOfworkAreas == 1:
                numberOfNodes = workAreaNodeList.getLength()
                nameNode = DomHelper.getInstance().searchNodeList(WorkAreaDom.NAME, workAreaNodeList.item(0).getChildNodes())
                nameTextNode = nameNode.getFirstChild()
                self.name = nameTextNode.getNodeValue()
            else:
                raise Exception("Wrong Number of WorkAreas: " + unicode(numberOfworkAreas))
            self.canvasNodeList = DomHelper.getInstance().getChildrenWithoutTextNodes(WorkAreaDom.FRAMES, workAreaNodeList.item(0).getChildNodes())
        else:
            raise Exception("workArea Node Not Found")
    

    def getName(self):
        return self.name
    

    def getCanvasNodes(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.canvasNodeList
# from org.allbinary.dom.DomHelper import DomHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


