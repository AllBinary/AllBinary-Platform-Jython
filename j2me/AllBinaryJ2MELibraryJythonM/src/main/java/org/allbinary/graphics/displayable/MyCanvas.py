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
# package org.allbinary.graphics.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.lcdui.Canvas import Canvas
from ab.org.allbinary.graphics.displayable.command.MyCommandInterface import MyCommandInterface
from ab.org.allbinary.graphics.displayable.DisplayableInterface import DisplayableInterface


@java_inherited_overloads
class MyCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Canvas, DisplayableInterface, MyCommandInterface))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("canvasStrings", None)
        vars(self).setdefault("stringUtil", None)
        vars(self).setdefault("displayInfo", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("childNameList", None)
        vars(self).setdefault("commandStack", None)
        vars(self).setdefault("commandListener", None)
        vars(self).setdefault("paused", False)
        vars(self).setdefault("touchME", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullCommandListener import NullCommandListener
        from ab.org.allbinary.input.TouchJ2ME import TouchJ2ME
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.canvasStrings = CanvasStrings.getInstance()
        self.stringUtil = StringUtil.getInstance()
        self.displayInfo = DisplayInfoSingleton.getInstance()
        if "name" not in vars(self): self.name = None
        if "childNameList" not in vars(self): self.childNameList = None
        if "commandStack" not in vars(self): self.commandStack = None
        self.commandListener = NullCommandListener.NULL_COMMAND_LISTENER
        if "paused" not in vars(self): self.paused = False
        self.touchME = TouchJ2ME()
    

    @java_hints(name="str", childNameList="BasicArrayList")
    def __init__(self, name, childNameList):
        MyCanvas._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.StdUtil import StdUtil
        super(MyCanvas, self).__init__()
        MyCanvas._init_fields(self)
        self.logUtil.putF(self.commonStrings.CONSTRUCTOR, self, self.commonStrings.CONSTRUCTOR)
        self.displayInfo.update(self, self.canvasStrings.CONSTRUCTOR)
        self.name = name
        self.childNameList = childNameList
        self.commandStack = StdUtil.getInstance().createStack()
    

    def getWidth(self):
        return java_super_call(super(MyCanvas, self), "getWidth")
    

    def getHeight(self):
        return java_super_call(super(MyCanvas, self), "getHeight")
    

    @java_hints(mode="bool")
    def setFullScreenMode(self, mode):
        java_super_call(super(MyCanvas, self), "setFullScreenMode", mode)
        self.displayInfo.update(self, self.canvasStrings.SET_FULL_SCREEN_MODE)
    

    @java_hints(w="int", h="int")
    def sizeChanged(self, w, h):
        self.displayInfo.update(self, self.canvasStrings.SIZE_CHANGED)
    _declared_sizeChanged = sizeChanged
    def sizeChanged(self, *args, **kwargs):
        if len(args) + len(kwargs) == 2 and (kwargs or (True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool))): return MyCanvas._declared_sizeChanged(self, *args, **kwargs)
        return super(MyCanvas, self).sizeChanged(*args, **kwargs)
    

    def getCommandStack(self):
        from ab.org.allbinary.util.ABStack import ABStack
        return self.commandStack
    

    @java_hints(command="Command")
    def isCommand(self, command):
        with self._lock:
            return MyCanvas.__dict__["_isCommand_unlocked"].__get__(self, MyCanvas)(command)

    @java_hints(command="Command")
    def _isCommand_unlocked(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        return self.commandStack.contains(command)
    

    @java_hints(command="Command")
    def addCommand(self, command):
        with self._lock:
            return MyCanvas.__dict__["_addCommand_unlocked"].__get__(self, MyCanvas)(command)

    @java_hints(command="Command")
    def _addCommand_unlocked(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        if not (self.commandStack.contains(command)):
            self.commandStack.push(command)
            java_super_call(super(MyCanvas, self), "addCommand", command)
    

    @java_hints(command="Command")
    def removeCommand(self, command):
        with self._lock:
            return MyCanvas.__dict__["_removeCommand_unlocked"].__get__(self, MyCanvas)(command)

    @java_hints(command="Command")
    def _removeCommand_unlocked(self, command):
        from ab.javax.microedition.lcdui.Command import Command
        self.commandStack.removeElement(command)
        java_super_call(super(MyCanvas, self), "removeCommand", command)
    

    def removeAllCommands(self):
        with self._lock:
            return MyCanvas.__dict__["_removeAllCommands_unlocked"].__get__(self, MyCanvas)()

    def _removeAllCommands_unlocked(self):
        from ab.javax.microedition.lcdui.Command import Command
        size = self.commandStack.size()
        for index in range(0, size):
            java_super_call(super(MyCanvas, self), "removeCommand", self.commandStack.pop())
    

    @java_hints(l="CommandListener")
    def setCommandListener(self, l):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        java_super_call(super(MyCanvas, self), "setCommandListener", l)
        self.commandListener = l
    

    def getCustomCommandListener(self):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        return self.commandListener
    

    def isPaused(self):
        with self._lock:
            return MyCanvas.__dict__["_isPaused_unlocked"].__get__(self, MyCanvas)()

    def _isPaused_unlocked(self):
        return self.paused
    

    def removePauseCommand(self):
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        self.removeCommand(MyCommandsFactory.getInstance().PAUSE_COMMAND)
    

    def pause(self):
        with self._lock:
            return MyCanvas.__dict__["_pause_unlocked"].__get__(self, MyCanvas)()

    def _pause_unlocked(self):
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        self.logUtil.putF(self.commonStrings.START, self, self.canvasStrings.PAUSE)
        self.removePauseCommand()
        self.addCommand(MyCommandsFactory.getInstance().RESUME_COMMAND)
        self.setPaused(True)
    

    def unPause(self):
        with self._lock:
            return MyCanvas.__dict__["_unPause_unlocked"].__get__(self, MyCanvas)()

    def _unPause_unlocked(self):
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        self.logUtil.putF(self.commonStrings.START, self, self.canvasStrings.UN_PAUSE)
        self.removeCommand(MyCommandsFactory.getInstance().RESUME_COMMAND)
        self.addCommand(MyCommandsFactory.getInstance().PAUSE_COMMAND)
        self.setPaused(False)
    

    # throws Exception
    def process(self):
        self.displayInfo.process()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    @java_hints(graphics="Graphics")
    def draw(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    @java_hints(displayable="MyCanvas")
    def hasChild(self, displayable):
        return self.childNameList.contains(displayable.name)
    

    def destroy(self):
        self.logUtil.putF("Destroyed MyCanvas", self, "destroy")
    

    @java_hints(isPaused="bool")
    def setPaused(self, isPaused):
        self.paused = isPaused
    

    @java_hints(keyCode="int", deviceId="int")
    def keyPressedByDevice(self, keyCode, deviceId):
        pass
    

    @java_hints(keyCode="int", deviceId="int")
    def keyRepeatedByDevice(self, keyCode, deviceId):
        pass
    

    @java_hints(keyCode="int", deviceId="int")
    def keyReleasedByDevice(self, keyCode, deviceId):
        pass
    

    @java_hints(x="int", y="int")
    def pointerDragged(self, x, y):
        self.touchME.pointerDragged(x, y)
    

    @java_hints(x="int", y="int")
    def pointerPressed(self, x, y):
        self.touchME.pointerPressed(x, y)
    

    @java_hints(x="int", y="int")
    def pointerReleased(self, x, y):
        self.touchME.pointerReleased(x, y)
    

    @java_hints(nextSongSound="Sound", leftVolume="int", rightVolume="int")
    def nextSong(self, nextSongSound, leftVolume, rightVolume):
        from ab.org.allbinary.media.audio.Sound import Sound
        pass
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.NullCommandListener import NullCommandListener
# from org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
# from org.allbinary.input.TouchJ2ME import TouchJ2ME
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABStack import ABStack
from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton


