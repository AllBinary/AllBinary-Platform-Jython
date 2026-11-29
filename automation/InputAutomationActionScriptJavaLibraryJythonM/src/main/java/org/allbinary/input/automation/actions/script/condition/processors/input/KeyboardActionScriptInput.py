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
# package org.allbinary.input.automation.actions.script.condition.processors.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.condition.processors.input.BasicProfileActionScriptInput import BasicProfileActionScriptInput
from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputInterface import KeyboardActionScriptInputInterface


@java_inherited_overloads
class KeyboardActionScriptInput(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicProfileActionScriptInput, KeyboardActionScriptInputInterface))
    NAME = "Keyboard"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("keyArray", None)
        vars(self).setdefault("keyboardActionScriptInputJPanel", None)
        vars(self).setdefault("press", False)
        vars(self).setdefault("release", False)
        vars(self).setdefault("delayBetweenKeys", 0)

    def _init_fields(self):
        from ab.org.allbinary.input.KeySingletonFactory import KeySingletonFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.keyArray = [KeySingletonFactory.getInstance(48)]
        if "keyboardActionScriptInputJPanel" not in vars(self): self.keyboardActionScriptInputJPanel = None
        if "press" not in vars(self): self.press = False
        if "release" not in vars(self): self.release = False
        if "delayBetweenKeys" not in vars(self): self.delayBetweenKeys = 0

    def __init__(self, *args):
        if len(args) == 1:
            KeyboardActionScriptInput._constructor1(self, *args)
        elif len(args) == 0:
            KeyboardActionScriptInput._constructor0(self, *args)
    

    def _constructor1(self, node):
        KeyboardActionScriptInput._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputJPanel import KeyboardActionScriptInputJPanel
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(KeyboardActionScriptInput, self).__init__(KeyboardActionScriptInput.NAME, node)
        KeyboardActionScriptInput._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        actionNode = DomSearchHelper.getNode(KeyboardActionScriptInputData.NAME, node.getChildNodes())
        if actionNode is not None:
            nodeList = actionNode.getChildNodes()
            vector = BasicArrayListD()
            for index in range(0, nodeList.getLength()):
                childNode = nodeList.item(index)
                if childNode.getNodeName().startsWith(KeyboardActionScriptInputData.KEY):
                    keyString = DomNodeHelper.getTextNodeValue(childNode)
                    vector.add(unicode(keyString))
                elif childNode.getNodeName().compareTo(KeyboardActionScriptInputData.DELAY_BETWEEN_KEYS) == 0:
                    time = DomNodeHelper.getTextNodeValue(childNode)
                    self.setDelayBetweenKeys(int(unicode(time)))
                elif childNode.getNodeName().compareTo(KeyboardActionScriptInputData.PRESS) == 0:
                    value = DomNodeHelper.getTextNodeValue(childNode)
                    self.setPress(unicode(value))
                elif childNode.getNodeName().compareTo(KeyboardActionScriptInputData.RELEASE) == 0:
                    value = DomNodeHelper.getTextNodeValue(childNode)
                    self.setRelease(unicode(value))
                else:
                    raise Exception("Action Script Input Unknown Node")
            self.setKeyArray(vector.toArrayType([None] * (vector.size())))
        else:
            raise Exception("Action Script Input Node Null")
        self.setAllowsChildren(False)
        if not (java_predicate(self, "isPress")) and not (java_predicate(self, "isRelease")):
            self.setNormal()
        self.keyboardActionScriptInputJPanel = KeyboardActionScriptInputJPanel(self)
    

    def _constructor0(self):
        KeyboardActionScriptInput._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputJPanel import KeyboardActionScriptInputJPanel
        super(KeyboardActionScriptInput, self).__init__(KeyboardActionScriptInput.NAME)
        KeyboardActionScriptInput._init_fields(self)
        if not (java_predicate(self, "isPress")) and not (java_predicate(self, "isRelease")):
            self.setNormal()
        self.setAllowsChildren(False)
        self.setTime(120)
        self.keyboardActionScriptInputJPanel = KeyboardActionScriptInputJPanel(self)
    

    def getDelayBetweenKeys(self):
        return self.delayBetweenKeys
    

    def setDelayBetweenKeys(self, delayBetweenKeys):
        self.delayBetweenKeys = delayBetweenKeys
    

    def isPress(self):
        return self.press
    

    def setPress(self, press):
        self.press = press
    

    def isRelease(self):
        return self.release
    

    def setRelease(self, release):
        self.release = release
    

    def isNormal(self):
        return java_predicate(self, "isRelease") and java_predicate(self, "isPress")
    

    def setNormal(self):
        self.setPress(True)
        self.setRelease(True)
    

    def getKeyArray(self):
        return self.keyArray
    

    def setKeyArray(self, keyArray):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        if keyArray is not None:
            self.logUtil.putF(CommonLabels.getInstance().START + len(keyArray), self, "setKeyArray")
        self.keyArray = keyArray
    

    def showDialog(self):
        self.keyboardActionScriptInputJPanel.getKeyActionJDialog().setVisible(True)
    

    def getText_j0(self):
        return self.getText(self.getKeyArray())
    

    def setText(self, text):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(unicode(CommonLabels.getInstance().START) + text, self, "setText")
        integerArray = self.integerArrayValue(text)
        self.setKeyArray(integerArray)
    

    @staticmethod
    def getText_j1(integerArray):
        from ab.org.allbinary.input.KeyUtil import KeyUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        index = 0
        stringBuffer = StringMaker()
        while index < len(integerArray):
            nextInteger = integerArray[index]
            if KeyUtil.isNormallyDisplayed(nextInteger):
                stringBuffer.append(KeyEvent.getKeyText(nextInteger))
            else:
                stringBuffer.append("&#" + unicode(nextInteger) + ";")
            index += 1
        return unicode(stringBuffer)

    def getText(self, *args):
        implementation = KeyboardActionScriptInput.__dict__.get("getText_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, KeyboardActionScriptInput)(*args)
        return super(KeyboardActionScriptInput, self).getText(*args)
    

    def integerArrayValue(self, text):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.input.KeySingletonFactory import KeySingletonFactory
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(unicode(CommonLabels.getInstance().START) + text, self, "integerArrayValue")
        vector = BasicArrayListD()
        index = 0
        while index < len(text):
            aChar = text[index]
            if aChar == '&':
                if text[index + 1] == '#':
                    endIndex = text.find(';', index + 1)
                    if endIndex != -1:
                        nextCharString = text[index + 2:endIndex]
                        self.logUtil.putF(unicode(CommonLabels.getInstance().NEXT) + " Char String: " + nextCharString, self, "integerArrayValue")
                        vector.add(unicode(nextCharString[index:len(nextCharString)]))
                        index = index + len(nextCharString) + 3
                        continue
            vector.add(KeySingletonFactory.getHashtable().get(unicode(aChar)))
            index += 1
        integerArray = vector.toArrayType([None] * (vector.size()))
        return integerArray
    

    def toHashMap(self):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        for index in range(0, len(self.getKeyArray())):
            hashMap.put(KeyboardActionScriptInputData.KEY + index, unicode(self.getKeyArray()[index]))
        hashMap.put(KeyboardActionScriptInputData.DELAY_BETWEEN_KEYS, unicode(self.getDelayBetweenKeys()))
        hashMap.put(KeyboardActionScriptInputData.PRESS, unicode(java_predicate(self, "isPress")))
        hashMap.put(KeyboardActionScriptInputData.RELEASE, unicode(java_predicate(self, "isRelease")))
        self.logUtil.putF("HashMap: " + unicode(hashMap), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = java_super_call(super(KeyboardActionScriptInput, self), "toXmlNode", document)
        node.appendChild(ModDomHelper.createNodeWithValueNodes(document, KeyboardActionScriptInputData.NAME, self.toHashMap()))
        return node
    

    # throws Exception
    def process(self, frame):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardInputAutomationProcessor import KeyboardInputAutomationProcessor
        KeyboardInputAutomationProcessor.process(self)
    

    def log(self):
        self.logUtil.putF(unicode(self), self, "log")
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(KeyboardActionScriptInput, self), "toString"))
        stringBuffer.append(" Text: ")
        stringBuffer.append(self.getText())
        stringBuffer.append(" isPress: ")
        stringBuffer.appendboolean(java_predicate(self, "isPress"))
        stringBuffer.append(" isRelease: ")
        stringBuffer.appendboolean(java_predicate(self, "isRelease"))
        stringBuffer.append(" Between Key Delay: ")
        stringBuffer.appendint(self.getDelayBetweenKeys())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from java.awt.event.KeyEvent import KeyEvent
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.input.KeySingletonFactory import KeySingletonFactory
# from org.allbinary.input.KeyUtil import KeyUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


