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



class ExitRunnable(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "midlet" not in vars(self): self.midlet = None
        if "processor" not in vars(self): self.processor = None
        if "isProgress" not in vars(self): self.isProgress = False
    

    def __init__(self, midlet, processor, isProgress):
        from ab.org.allbinary.canvas.Processor import Processor
        ExitRunnable._init_fields(self)
        self.midlet = midlet
        self.isProgress = isProgress
        self.processor = processor
    

    def run(self):
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        try:
            self.logUtil.putF(self.commonStrings.START_RUNNABLE, self, self.commonStrings.RUN)
            self.midlet.destroyAppInRunnable(False, self.isProgress)
            self.midlet.setDisplay(NullCanvas.NULL_CANVAS)
            self.midlet.notifyDestroyed()
            self.logUtil.putF(self.commonStrings.END_RUNNABLE, self, self.commonStrings.RUN)
            self.processor.process()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
            try:
                self.processor.process()
            except Exception as e2:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


