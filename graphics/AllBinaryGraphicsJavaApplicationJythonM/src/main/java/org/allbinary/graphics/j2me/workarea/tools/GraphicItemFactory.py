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
# package org.allbinary.graphics.j2me.workarea.tools

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GraphicItemFactory(object):
    instance = None

    def _init_fields(self):
        if "graphicItems" not in vars(self): self.graphicItems = None
        self.DEFAULT = SelectionToolFactory()
    

    @staticmethod
    def getInstance_j0():
        return GraphicItemFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
        from ab.org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItemFactory import LinesGraphicItemFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        GraphicItemFactory._init_fields(self)
        self.graphicItems = StdUtil.getInstance().createHashMap()
        self.graphicItems.put(LinesGraphicItem.getStaticName(), LinesGraphicItemFactory())
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(itemName="str")
    def getInstance_j1_1(self, itemName):
        graphicsItemInterfaceFactoryInterface = self.graphicItems.get(itemName)
        if graphicsItemInterfaceFactoryInterface is None:
            graphicsItemInterfaceFactoryInterface = self.DEFAULT
        return graphicsItemInterfaceFactoryInterface
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(graphicItemNodeList="BasicArrayList")
    def getInstance_j1_2(self, graphicItemNodeList):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemBuilder import GraphicItemBuilder
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.log.LOGGING import LOGGING
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Node import Node
        numberOfItems = graphicItemNodeList.size()
        graphicItemHashMap = StdUtil.getInstance().createHashMap()
        if LOGGING.contains(LOGGING.MENUEVENT):
            pass
        for index in range(0, numberOfItems):
            graphicItem = GraphicItemBuilder.getInstance(graphicItemNodeList.get(index))
            graphicItemHashMap.put(graphicItem.getTreeNode(), graphicItem)
        return graphicItemHashMap

    def getInstance(self=None, *args):
        if self is None and not args: return GraphicItemFactory.getInstance_j0()
        if len(args) == 1 and True and (args[0] is None or isinstance(args[0], basestring)):
            return GraphicItemFactory.__dict__["getInstance_j1_1"].__get__(self, GraphicItemFactory)(*args)
        if len(args) == 1:
            return GraphicItemFactory.__dict__["getInstance_j1_2"].__get__(self, GraphicItemFactory)(*args)
        implementation = GraphicItemFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GraphicItemFactory)(*args)
        return super(GraphicItemFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.log.LOGGING import LOGGING
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Node import Node
from ab.org.allbinary.graphics.j2me.workarea.tools.SelectionToolFactory import SelectionToolFactory


def _GraphicItemFactory_instance():
    return GraphicItemFactory()

lazy_static(GraphicItemFactory, "instance", _GraphicItemFactory_instance)

