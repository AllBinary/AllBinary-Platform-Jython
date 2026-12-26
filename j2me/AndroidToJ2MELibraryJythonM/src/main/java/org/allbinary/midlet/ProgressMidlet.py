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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.midlet.AllBinaryMidlet import AllBinaryMidlet


#AndroidToJ2ME
@java_inherited_overloads
class ProgressMidlet(AllBinaryMidlet):
    def _java_defaults(self):
        vars(self).setdefault("abeClientInformation", None)

    def _init_fields(self):
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
    

    @java_hints(clientInformationFactory="ClientInformationFactory")
    def __init__(self, clientInformationFactory):
        ProgressMidlet._java_defaults(self)
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.globals.Globals import Globals
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
        super(ProgressMidlet, self).__init__()
        ProgressMidlet._init_fields(self)
        Globals.getInstance().init(TsUtil.getInstance().getClassClassLoader(self), StringUtil.getInstance().EMPTY_STRING)
        self.preInit()
        self.abeClientInformation = clientInformationFactory.getInstance()
    

    def preInit(self):
        pass
    

    @java_hints(isProgress="bool")
    def exitProgress(self, isProgress):
        from ab.org.allbinary.midlet.MidletExitProcessorFactory import MidletExitProcessorFactory
        from ab.org.allbinary.midlet.ExitRunnable import ExitRunnable
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
        from ab.org.allbinary.thread.ThreadPool import ThreadPool
        processor = MidletExitProcessorFactory.getInstance().getExitInstance(self)
        try:
            primaryThreadPool = PrimaryThreadPool.getInstance()
            runnable = ExitRunnable(self, processor, isProgress)
            primaryThreadPool.runTask(runnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "exit", e)
            try:
                processor.process()
            except Exception as e2:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "exit", e)
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.globals.Globals import Globals
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
# from org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
# from org.allbinary.thread.ThreadPool import ThreadPool


