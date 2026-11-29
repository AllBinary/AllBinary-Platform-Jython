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
# package org.allbinary.midlet

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.lcdui.CommandListener import CommandListener
from ab.javax.microedition.midlet.MIDlet import MIDlet


@java_inherited_overloads
class AllBinaryMidlet(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MIDlet, CommandListener))
    NULL_ALLBINARY_MIDLET = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("SET_DISPLAY", None)
        vars(self).setdefault("SETTING_", None)
        vars(self).setdefault("_DISPLAY_", None)
        vars(self).setdefault("SETTING_NO_TITLE", None)
        vars(self).setdefault("hashtable", None)
        vars(self).setdefault("midletDestroyed", False)

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.SET_DISPLAY = "setDisplay"
        self.SETTING_ = "Setting: "
        self._DISPLAY_ = " Display: "
        self.SETTING_NO_TITLE = "Setting: No Title, Display: "
        self.hashtable = StdUtil.getInstance().createHashtable()
        if "midletDestroyed" not in vars(self): self.midletDestroyed = False
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if AllBinaryMidlet.NULL_ALLBINARY_MIDLET == NullUtil.getInstance().NULL_OBJECT:
            AllBinaryMidlet.NULL_ALLBINARY_MIDLET = AllBinaryMidlet()
        return AllBinaryMidlet.NULL_ALLBINARY_MIDLET
    

    def __init__(self):
        AllBinaryMidlet._java_defaults(self)
        super(AllBinaryMidlet, self).__init__()
        AllBinaryMidlet._init_fields(self)
        self.logUtil.putF(self.commonStrings.CONSTRUCTOR, self, "AllBinaryMidlet::AllBinaryMidlet")
    

    def setDisplay(self, newDisplay):
        from ab.javax.microedition.lcdui.Display import Display
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        title = StringUtil.getInstance().EMPTY_STRING
        if newDisplay != NullCanvas.NULL_CANVAS:
            title = newDisplay.getTitle()
            self.logUtil.putF(unicode(StringMaker().append(self.SETTING_).append(title).append(self._DISPLAY_).append(StringUtil.getInstance().toString(newDisplay))), self, self.SET_DISPLAY)
        display = self.getDisplay()
        display.setCurrent(newDisplay)
    

    def getDisplay(self):
        from ab.javax.microedition.lcdui.Display import Display
        return Display.getDisplay(self)
    

    def getCurrentDisplayable(self):
        from ab.javax.microedition.lcdui.Display import Display
        from ab.javax.microedition.lcdui.Displayable import Displayable
        return Display.getDisplay(self).getCurrent()
    

    def setDestroyed(self, destroyed):
        self.midletDestroyed = destroyed
    

    def isDestroyed(self):
        return self.midletDestroyed
    

    # throws MIDletStateChangeException
    def startApp(self):
        from ab.javax.microedition.midlet.MIDletStateChangeException import MIDletStateChangeException
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def pauseApp(self):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def destroyAppInRunnable(self, unconditional, isProgress):
        pass
    

    def destroyApp(self, unconditional):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.system.Memory import Memory
        METHOD_NAME = "AllBinaryMidlet::destroyApp"
        try:
            self.logUtil.putF(self.commonStrings.START, self, METHOD_NAME)
            PreLogUtil.put(Memory.getInfo(), self, METHOD_NAME)
            self.setDestroyed(True)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, METHOD_NAME, e)
    

    # throws Exception
    def setStartStateHashtable(self, hashtable):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append(StringUtil.getInstance().toString(hashtable))), self, "setStartStateHashtable")
        self.hashtable = hashtable
    

    # throws Exception
    def getStartStateHashtable(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append(StringUtil.getInstance().toString(self.hashtable))), self, "getStartStateHashtable")
        return self.hashtable
    

    # throws Exception
    def getCurrentStateHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(self.commonStrings.START, self, "getStateHashtable")
        return StdUtil.getInstance().NULL_TABLE
    

    def commandAction(self, command, displayable):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.javax.microedition.lcdui.Displayable import Displayable
        pass
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.Display import Display
# from javax.microedition.lcdui.Displayable import Displayable
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from javax.microedition.midlet.MIDletStateChangeException import MIDletStateChangeException
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.system.Memory import Memory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _AllBinaryMidlet_NULL_ALLBINARY_MIDLET():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(AllBinaryMidlet, "NULL_ALLBINARY_MIDLET", _AllBinaryMidlet_NULL_ALLBINARY_MIDLET)

