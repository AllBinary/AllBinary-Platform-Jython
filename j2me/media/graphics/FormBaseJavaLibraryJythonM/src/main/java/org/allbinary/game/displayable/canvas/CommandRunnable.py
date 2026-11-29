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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals



class CommandRunnable(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "commandFormInputProcessor" not in vars(self): self.commandFormInputProcessor = None
        if "command" not in vars(self): self.command = None
    

    def __init__(self, commandFormInputProcessor, command):
        from ab.javax.microedition.lcdui.Command import Command
        CommandRunnable._init_fields(self)
        self.commandFormInputProcessor = commandFormInputProcessor
        self.command = command
    

    def run(self):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        try:
            self.logUtil.putF(self.commonStrings.START_RUNNABLE, self, self.commonStrings.RUN)
            canvas = self.commandFormInputProcessor.getCanvas()
            commandListener = canvas.getCustomCommandListener()
            commandListener.commandAction(self.command, canvas)
            self.logUtil.putF(self.commonStrings.END_RUNNABLE, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


