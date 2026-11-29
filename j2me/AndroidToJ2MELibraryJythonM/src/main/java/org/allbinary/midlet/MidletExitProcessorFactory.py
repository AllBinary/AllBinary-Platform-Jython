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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MidletExitProcessorFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return MidletExitProcessorFactory.instance
    

    def getExitInstance(self, midlet):
        from ab.org.allbinary.midlet.MidletExitProcessor import MidletExitProcessor
        from ab.javax.microedition.midlet.MIDlet import MIDlet
        from ab.org.allbinary.AppletUtil import AppletUtil
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.canvas.Processor import Processor
        if AppletUtil.isAppletLoader(midlet) or java_predicate(J2MEUtil, "isJ2ME"):
            return Processor.getInstance()
        else:
            return MidletExitProcessor(midlet)
# from javax.microedition.midlet.MIDlet import MIDlet
# from org.allbinary.AppletUtil import AppletUtil
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.canvas.Processor import Processor


def _MidletExitProcessorFactory_instance():
    return MidletExitProcessorFactory()

lazy_static(MidletExitProcessorFactory, "instance", _MidletExitProcessorFactory_instance)

