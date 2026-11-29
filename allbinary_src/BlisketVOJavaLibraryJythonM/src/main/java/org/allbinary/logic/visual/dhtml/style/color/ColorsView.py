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
# package org.allbinary.logic.visual.dhtml.style.color

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class ColorsView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        self.commonPhoneStrings = CommonPhoneStrings.getInstance()
        self.HEXRADIX = 16
        self.MAX = 255
        self.delta = 20
    

    def __init__(self):
        ColorsView._init_fields(self)
    

    # throws Exception
    def getColorNode(self, document, redIndex, greenIndex, blueIndex):
        from ab.org.allbinary.logic.visual.dhtml.style.color.ColorData import ColorData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hexColorStringBuffer = StringMaker()
        if redIndex < self.HEXRADIX:
            hexColorStringBuffer.append(self.commonPhoneStrings.ZERO)
        hexColorStringBuffer.append(Integer.toString(redIndex, self.HEXRADIX))
        if greenIndex < self.HEXRADIX:
            hexColorStringBuffer.append(self.commonPhoneStrings.ZERO)
        hexColorStringBuffer.append(Integer.toString(greenIndex, self.HEXRADIX))
        if blueIndex < self.HEXRADIX:
            hexColorStringBuffer.append(self.commonPhoneStrings.ZERO)
        hexColorStringBuffer.append(Integer.toString(blueIndex, self.HEXRADIX))
        colorNode = ModDomHelper.createNameValueNodes(document, ColorData.getInstance().NAME, unicode(hexColorStringBuffer))
        return colorNode
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.dhtml.style.color.ColorsData import ColorsData
        from ab.org.allbinary.logic.visual.dhtml.style.color.ColorData import ColorData
        from ab.org.allbinary.logic.visual.dhtml.style.color.ColorData import ColorData
        from ab.org.allbinary.logic.visual.dhtml.style.color.ColorData import ColorData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = ModDomHelper.createNameValueNodes(document, ColorsData.getInstance().NAME, "RGB Colors In Hex")
        blackNode = ModDomHelper.createNameValueNodes(document, ColorData.getInstance().NAME, "000000")
        node.appendChild(blackNode)
        for index in range(0, self.MAX, self.delta):
            hexColorStringBuffer = StringMaker()
            if index < self.HEXRADIX:
                hexColorStringBuffer.append(self.commonPhoneStrings.ZERO)
            hexColorStringBuffer.append(Integer.toString(index, self.HEXRADIX))
            if index < self.HEXRADIX:
                hexColorStringBuffer.append(self.commonPhoneStrings.ZERO)
            hexColorStringBuffer.append(Integer.toString(index, self.HEXRADIX))
            if index < self.HEXRADIX:
                hexColorStringBuffer.append(self.commonPhoneStrings.ZERO)
            hexColorStringBuffer.append(Integer.toString(index, self.HEXRADIX))
            colorNode = ModDomHelper.createNameValueNodes(document, ColorData.getInstance().NAME, unicode(hexColorStringBuffer))
            node.appendChild(colorNode)
        whiteNode = ModDomHelper.createNameValueNodes(document, ColorData.getInstance().NAME, "FFFFFF")
        node.appendChild(whiteNode)
        for blueIndex in range(int(self.MAX / 2), self.MAX, self.delta):
            for greenIndex in range(0, int(self.MAX / 2), self.delta):
                for redIndex in range(0, int(self.MAX / 2), self.delta):
                    node.appendChild(self.getColorNode(document, redIndex, greenIndex, blueIndex))
        for redIndex in range(int(self.MAX / 2), self.MAX, self.delta):
            for greenIndex in range(0, int(self.MAX / 2), self.delta):
                for blueIndex in range(0, int(self.MAX / 2), self.delta):
                    node.appendChild(self.getColorNode(document, redIndex, greenIndex, blueIndex))
        for greenIndex in range(int(self.MAX / 2), self.MAX, self.delta):
            for redIndex in range(0, int(self.MAX / 2), self.delta):
                for blueIndex in range(0, int(self.MAX / 2), self.delta):
                    node.appendChild(self.getColorNode(document, redIndex, greenIndex, blueIndex))
        for greenIndex in range(0, self.MAX, 2 * self.delta):
            for redIndex in range(0, self.MAX, 2 * self.delta):
                for blueIndex in range(0, self.MAX, 2 * self.delta):
                    node.appendChild(self.getColorNode(document, redIndex, greenIndex, blueIndex))
        return node
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


