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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.BasicProfileActionScriptOutput import BasicProfileActionScriptOutput
from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputInterface import ImageActionScriptOutputInterface


@java_inherited_overloads
class ImageActionScriptOutput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicProfileActionScriptOutput, ImageActionScriptOutputInterface))
    NAME = "Captures"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("saved", False)
        vars(self).setdefault("display", False)
        vars(self).setdefault("imageTypes", None)
        vars(self).setdefault("actionScriptOutputJPanel", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.saved = False
        self.display = False
        if "imageTypes" not in vars(self): self.imageTypes = None
        if "actionScriptOutputJPanel" not in vars(self): self.actionScriptOutputJPanel = None

    def __init__(self, *args):
        if len(args) == 1:
            ImageActionScriptOutput._constructor1(self, *args)
        elif len(args) == 0:
            ImageActionScriptOutput._constructor0(self, *args)
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        ImageActionScriptOutput._java_defaults(self)
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageTypes import ImageTypes
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputJPanel import ImageActionScriptOutputJPanel
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(ImageActionScriptOutput, self).__init__(ImageActionScriptOutput.NAME, node)
        ImageActionScriptOutput._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        actionNode = DomSearchHelper.getNode(ImageActionScriptOutputData.NAME, node.getChildNodes())
        if actionNode is not None:
            nodeList = actionNode.getChildNodes()
            for index in range(0, nodeList.getLength()):
                childNode = nodeList.item(index)
                if java_compare_to(childNode.getNodeName(), ImageActionScriptOutputData.SAVE) == 0:
                    booleanString = DomNodeHelper.getTextNodeValue(childNode)
                    self.setSaved(booleanString)
                elif java_compare_to(childNode.getNodeName(), ImageActionScriptOutputData.DISPLAY) == 0:
                    booleanString = DomNodeHelper.getTextNodeValue(childNode)
                    self.setSaved(booleanString)
                elif java_compare_to(childNode.getNodeName(), ImageActionScriptOutputData.TYPES) == 0:
                    self.setImageTypes(ImageTypes(childNode))
                else:
                    raise Exception("Action Script Output Unknown Node")
        else:
            raise Exception("Action Script Output Node Null")
        self.setAllowsChildren(False)
        self.actionScriptOutputJPanel = ImageActionScriptOutputJPanel(self)
    

    def _constructor0(self):
        ImageActionScriptOutput._java_defaults(self)
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageTypes import ImageTypes
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputJPanel import ImageActionScriptOutputJPanel
        super(ImageActionScriptOutput, self).__init__(ImageActionScriptOutput.NAME)
        ImageActionScriptOutput._init_fields(self)
        self.setImageTypes(ImageTypes())
        self.setAllowsChildren(False)
        self.actionScriptOutputJPanel = ImageActionScriptOutputJPanel(self)
    

    def getActionScriptOutputJPanel(self):
        return self.actionScriptOutputJPanel
    

    def toHashMap(self):
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(ImageActionScriptOutputData.DISPLAY, java_str(java_predicate(self, "isDisplay")))
        hashMap.put(ImageActionScriptOutputData.SAVE, java_str(java_predicate(self, "isSaved")))
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputData import ImageActionScriptOutputData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = java_super_call(super(ImageActionScriptOutput, self), "toXmlNode", document)
        newNode = getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, ImageActionScriptOutputData.NAME, self.toHashMap())
        newNode.appendChild(self.getImageTypes().toXmlNode(document))
        node.appendChild(newNode)
        return node
    

    # throws Exception
    @java_hints(frame="int")
    def process(self, frame):
        from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ImageActionScriptOutputProcessor import ImageActionScriptOutputProcessor
        ImageActionScriptOutputProcessor.process(self, frame)
    

    def showDialog(self):
        self.actionScriptOutputJPanel.getCapturedImageActionJDialog().setVisible(True)
    

    def isSaved(self):
        return self.saved
    

    @java_hints(saved="bool")
    def setSaved(self, saved):
        self.saved = saved
    

    def isDisplay(self):
        return self.display
    

    @java_hints(display="bool")
    def setDisplay(self, display):
        self.display = display
    

    def future_toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(" Is Save: ")
        stringBuffer.appendboolean(java_predicate(self, "isSaved"))
        stringBuffer.append(" Is Display: ")
        stringBuffer.appendboolean(java_predicate(self, "isDisplay"))
        stringBuffer.append(" ")
        stringBuffer.append(unicode(self.getImageTypes()))
        return unicode(stringBuffer)
    

    def log(self):
        self.logUtil.putF(self.future_toString(), self, "log")
    

    def getImageTypes(self):
        return self.imageTypes
    

    @java_hints(imageTypes="ImageTypes")
    def setImageTypes(self, imageTypes):
        self.imageTypes = imageTypes
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


