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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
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
    

    @java_hints(node="Node")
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
            index = 0
            while index < nodeList.getLength():
                childNode = nodeList.item(index)
                if childNode.getNodeName().startswith(KeyboardActionScriptInputData.KEY):
                    keyString = DomNodeHelper.getTextNodeValue(childNode)
                    vector.add(int(keyString))
                elif java_compare_to(childNode.getNodeName(), KeyboardActionScriptInputData.DELAY_BETWEEN_KEYS) == 0:
                    time = DomNodeHelper.getTextNodeValue(childNode)
                    self.setDelayBetweenKeys(int(int(time)))
                elif java_compare_to(childNode.getNodeName(), KeyboardActionScriptInputData.PRESS) == 0:
                    value = DomNodeHelper.getTextNodeValue(childNode)
                    self.setPress((unicode(value).lower() == "true"))
                elif java_compare_to(childNode.getNodeName(), KeyboardActionScriptInputData.RELEASE) == 0:
                    value = DomNodeHelper.getTextNodeValue(childNode)
                    self.setRelease((unicode(value).lower() == "true"))
                else:
                    raise Exception("Action Script Input Unknown Node")
                index += 1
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
    

    @java_hints(delayBetweenKeys="int")
    def setDelayBetweenKeys(self, delayBetweenKeys):
        self.delayBetweenKeys = delayBetweenKeys
    

    def isPress(self):
        return self.press
    

    @java_hints(press="bool")
    def setPress(self, press):
        self.press = press
    

    def isRelease(self):
        return self.release
    

    @java_hints(release="bool")
    def setRelease(self, release):
        self.release = release
    

    def isNormal(self):
        return java_predicate(self, "isRelease") and java_predicate(self, "isPress")
    

    def setNormal(self):
        self.setPress(True)
        self.setRelease(True)
    

    def getKeyArray(self):
        return self.keyArray
    

    @java_hints(keyArray="list[int]")
    def setKeyArray(self, keyArray):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        if keyArray is not None:
            self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().START,)][0] is not None else "null") + unicode(len(keyArray)), self, "setKeyArray")
        self.keyArray = keyArray
    

    def showDialog(self):
        self.keyboardActionScriptInputJPanel.getKeyActionJDialog().setVisible(True)
    

    def getText_j0(self):
        return self.getText(self.getKeyArray())
    

    @java_hints(text="str")
    def setText(self, text):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().START,)][0] is not None else "null") + (text if text is not None else "null"), self, "setText")
        integerArray = self.integerArrayValue(text)
        self.setKeyArray(integerArray)
    

    @staticmethod
    @java_hints(integerArray="list[int]")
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
                stringBuffer.append("&#" + java_str(nextInteger) + ";")
            index = index + 1 if index != 2147483647 else -2147483648
        return unicode(stringBuffer)

    def getText(self, *args):
        implementation = KeyboardActionScriptInput.__dict__.get("getText_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, KeyboardActionScriptInput)(*args)
        return super(KeyboardActionScriptInput, self).getText(*args)
    

    @java_hints(text="str")
    def integerArrayValue(self, text):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.input.KeySingletonFactory import KeySingletonFactory
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().START,)][0] is not None else "null") + (text if text is not None else "null"), self, "integerArrayValue")
        vector = BasicArrayListD()
        index = 0
        while index < len(text):
            aChar = text[index]
            if aChar == '&':
                if text[(_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)] == '#':
                    endIndex = java_index_of(text, ';', (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    if endIndex != -1:
                        nextCharString = java_substring(text, (_jw if [_jw for _jw in (index + 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), endIndex)
                        self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().NEXT,)][0] is not None else "null") + " Char String: " + (nextCharString if nextCharString is not None else "null"), self, "integerArrayValue")
                        vector.add(int(java_substring(nextCharString, index, len(nextCharString))))
                        index = (_jw if [_jw for _jw in (index + len(nextCharString) + 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                        continue
            vector.add(KeySingletonFactory.getHashtable().get(java_str(aChar)))
            index = index + 1 if index != 2147483647 else -2147483648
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
        index = 0
        while index < len(self.getKeyArray()):
            hashMap.put((KeyboardActionScriptInputData.KEY if KeyboardActionScriptInputData.KEY is not None else "null") + unicode(index), java_str(self.getKeyArray()[index]))
            index += 1
        hashMap.put(KeyboardActionScriptInputData.DELAY_BETWEEN_KEYS, java_str(self.getDelayBetweenKeys()))
        hashMap.put(KeyboardActionScriptInputData.PRESS, java_str(java_predicate(self, "isPress")))
        hashMap.put(KeyboardActionScriptInputData.RELEASE, java_str(java_predicate(self, "isRelease")))
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = java_super_call(super(KeyboardActionScriptInput, self), "toXmlNode", document)
        node.appendChild(getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, KeyboardActionScriptInputData.NAME, self.toHashMap()))
        return node
    

    # throws Exception
    @java_hints(frame="int")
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


