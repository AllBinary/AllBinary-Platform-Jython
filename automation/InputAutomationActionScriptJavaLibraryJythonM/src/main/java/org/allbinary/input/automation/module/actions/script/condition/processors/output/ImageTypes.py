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
# package org.allbinary.input.automation.module.actions.script.condition.processors.output

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class ImageTypes(object):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.vector = BasicArrayListD()

    def __init__(self, *args):
        if len(args) == 0:
            ImageTypes._constructor0(self, *args)
        elif len(args) == 1:
            ImageTypes._constructor1(self, *args)
    

    def _constructor0(self):
        ImageTypes._init_fields(self)
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        ImageTypes._init_fields(self)
        nodeList = node.getChildNodes()
        index = 0
        while index < nodeList.getLength():
            childNode = nodeList.item(index)
            if java_compare_to(childNode.getNodeName(), ImageActionScriptOutputData.TYPE) == 0:
                nextImageTypeString = DomNodeHelper.getTextNodeValue(childNode)
                self.getVector().add(InputImageType.getInstance(nextImageTypeString))
            else:
                raise Exception("ImageTypes Unknown Node")
            index += 1
    

    @staticmethod
    @java_hints(anyType="list[object]")
    def valueOf(anyType):
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        imageTypes = ImageTypes()
        for index in range(0, len(anyType)):
            imageType = InputImageType.getInstance(anyType[index])
            imageTypes.getVector().add(imageType)
        return imageTypes
    

    def getVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.vector
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        newNode = document.createElement(ImageActionScriptOutputData.TYPES)
        size = self.vector.size()
        for index in range(0, size):
            imageType = self.vector.get(index)
            newNode.appendChild(ModDomHelper.createTextNode(document, ImageActionScriptOutputData.TYPE, imageType.getName()))
        return newNode
    

    def toString(self):
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("ImageTypes: ")
        size = self.vector.size()
        for index in range(0, size):
            imageType = self.vector.get(index)
            stringBuffer.append(imageType.getName())
            if index < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                stringBuffer.append(", ")
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.input.media.image.InputImageType import InputImageType
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


