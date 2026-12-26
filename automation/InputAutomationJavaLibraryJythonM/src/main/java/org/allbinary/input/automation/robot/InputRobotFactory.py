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
# package org.allbinary.input.automation.robot

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputRobotFactory(object):
    inputRobotFactory = None

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.hashtable = StdUtil.getInstance().createHashtable()
        if "helpSetListenerInterface" not in vars(self): self.helpSetListenerInterface = None
    

    # throws Exception
    @staticmethod
    def getInstance():
        return InputRobotFactory.inputRobotFactory
    

    def __init__(self):
        from ab.org.allbinary.input.automation.robot.InputRobot import InputRobot
        InputRobotFactory._init_fields(self)
        try:
            graphenv = GraphicsEnvironment.getLocalGraphicsEnvironment()
            screens = graphenv.getScreenDevices()
            inputRobotInterface = None
            for i in range(0, len(screens)):
                inputRobotInterface = InputRobot(screens[i])
                self.logUtil.putF("Adding Robot: " + (_js if [_js for _js in (inputRobotInterface.getName(),)][0] is not None else "null"), self, "getRobots")
                self.get().put(inputRobotInterface.getName(), inputRobotInterface)
            self.logUtil.putF("Number Of Robots: " + unicode(self.hashtable.size()), self, "getRobots")
        except Exception as e:
            self.logUtil.putF(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(helpSetListenerInterface="HelpSetListener")
    def addListener(self, helpSetListenerInterface):
        self.helpSetListenerInterface = helpSetListenerInterface
    

    # throws Exception
    @java_hints(inputRobotInterface="InputRobotInterface")
    def add(self, inputRobotInterface):
        from ab.org.allbinary.logic.java.help.JavaHelpSetNotifier import JavaHelpSetNotifier
        self.logUtil.putF("Adding InputRobotInterface: " + (_js if [_js for _js in (inputRobotInterface.getName(),)][0] is not None else "null"), self, "add")
        self.get().put(inputRobotInterface.getName(), inputRobotInterface)
        helpSet = inputRobotInterface.getHelpSet()
        if self.helpSetListenerInterface is not None:
            if helpSet is not None:
                if not (JavaHelpSetNotifier.isNotified(helpSet)):
                    helpSetEvent = HelpSetEvent(self, helpSet, HelpSetEvent.HELPSET_ADDED)
                    self.helpSetListenerInterface.helpSetAdded(helpSetEvent)
            else:
                self.logUtil.putF("Null HelpSet For: " + (_js if [_js for _js in (inputRobotInterface.getName(),)][0] is not None else "null"), self, "add")
        else:
            self.logUtil.putF("No HelpSet Listener", self, "add")
    

    # throws Exception
    def loadLibraries_j0(self):
        from ab.java.util.Set import Set
        set = self.get().keySet()
        self.logUtil.putF("Loading Libraries", self, "loadLibraries")
        nameArray = set.toArray()
        size = len(nameArray)
        for index in range(0, size):
            inputRobotInterface = InputRobotFactory.getInstance().get(nameArray[index])
            InputRobotFactory.loadLibrary(inputRobotInterface)
    

    # throws Exception
    @staticmethod
    @java_hints(collection="Collection")
    def loadLibraries_j1(collection):
        from ab.java.util.Collection import Collection
        from ab.java.util.Iterator import Iterator
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        logUtil = LogUtil.getInstance()
        logUtil.putF("Loading Libraries", "InputRobotFactory", "loadLibraries")
        iterator = collection.iterator()
        while java_predicate(iterator, "hasNext"):
            InputRobotFactory.loadLibrary(iterator.next())

    def loadLibraries(self, *args):
        implementation = InputRobotFactory.__dict__.get("loadLibraries_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputRobotFactory)(*args)
        return super(InputRobotFactory, self).loadLibraries(*args)
    

    # throws Exception
    @staticmethod
    @java_hints(inputRobotInterface="InputRobotInterface")
    def loadLibrary(inputRobotInterface):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.java.anyType.InterfaceUtil import InterfaceUtil
        from ab.org.allbinary.logic.system.loader.SecuredNativeLibraryInterface import SecuredNativeLibraryInterface
        logUtil = LogUtil.getInstance()
        if InterfaceUtil.isImplemented(SecuredNativeLibraryInterface, inputRobotInterface):
            logUtil.putF("Loading Library: " + (_js if [_js for _js in (inputRobotInterface.getName(),)][0] is not None else "null"), "InputRobotFactory", "loadLibraries")
            securedNativeLibraryInterface = inputRobotInterface
            securedNativeLibraryInterface.load()
    

    # throws Exception
    def unloadLibraries(self):
        from ab.java.util.Set import Set
        from ab.org.allbinary.logic.java.anyType.InterfaceUtil import InterfaceUtil
        from ab.org.allbinary.logic.system.loader.SecuredNativeLibraryInterface import SecuredNativeLibraryInterface
        self.logUtil.putF("Unloading Libraries", self, "unloadLibraries")
        set = self.get().keySet()
        inputRobotInterface = None
        inputRobotArray = set.toArray()
        size = len(inputRobotArray)
        for index in range(0, size):
            inputRobotInterface = self.get(inputRobotArray[index])
            if InterfaceUtil.isImplemented(SecuredNativeLibraryInterface, inputRobotInterface):
                self.logUtil.putF("Unloading Library: " + (_js if [_js for _js in (inputRobotInterface.getName(),)][0] is not None else "null"), self, "unloadLibraries")
                securedNativeLibraryInterface = inputRobotInterface
                securedNativeLibraryInterface.unload()
    

    # throws Exception
    def get_j0(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.hashtable
    

    @java_hints(name="str")
    def get_j1(self, name):
        self.logUtil.putF("Getting Robot: " + (name if name is not None else "null"), self, "getRobots")
        return self.hashtable.get(name)

    def get(self, *args):
        implementation = InputRobotFactory.__dict__.get("get_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputRobotFactory)(*args)
        return super(InputRobotFactory, self).get(*args)
# from java.awt.GraphicsDevice import GraphicsDevice
# from java.awt.GraphicsEnvironment import GraphicsEnvironment
# from java.util.Collection import Collection
# from java.util.Iterator import Iterator
# from java.util.Set import Set
# from javax.help.HelpSet import HelpSet
# from javax.help.event.HelpSetEvent import HelpSetEvent
# from javax.help.event.HelpSetListener import HelpSetListener
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.help.JavaHelpSetNotifier import JavaHelpSetNotifier
# from org.allbinary.logic.java.anyType.InterfaceUtil import InterfaceUtil
# from org.allbinary.logic.system.loader.SecuredNativeLibraryInterface import SecuredNativeLibraryInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable


def _InputRobotFactory_inputRobotFactory():
    return InputRobotFactory()

lazy_static(InputRobotFactory, "inputRobotFactory", _InputRobotFactory_inputRobotFactory)

