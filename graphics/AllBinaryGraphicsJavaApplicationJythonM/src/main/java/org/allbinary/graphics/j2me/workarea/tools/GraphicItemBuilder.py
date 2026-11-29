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



class GraphicItemBuilder(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def getInstance(node):
        from ab.org.allbinary.graphics.j2me.workarea.tools.PointsDomUtil import PointsDomUtil
        from ab.org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
        from ab.org.w3c.dom.Node import Node
        graphicItemName = node.getNodeName()
        if ((graphicItemName > PointsDomUtil.getInstance().LINES) - (graphicItemName < PointsDomUtil.getInstance().LINES)) == 0:
            return LinesGraphicItem(node)
        else:
            raise Exception("Graphic Item Does Not Exist: " + graphicItemName)
# from org.w3c.dom.Node import Node


