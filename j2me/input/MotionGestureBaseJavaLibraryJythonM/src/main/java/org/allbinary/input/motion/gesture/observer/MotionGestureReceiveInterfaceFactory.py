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
# package org.allbinary.input.motion.gesture.observer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate


class MotionGestureReceiveInterfaceFactory(object):
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.input.motion.gesture.observer.ResolveCompleteMotionGestureListener import ResolveCompleteMotionGestureListener
        from ab.org.allbinary.input.motion.gesture.observer.NullCompleteMotionGestureReceiver import NullCompleteMotionGestureReceiver
        from ab.org.allbinary.input.motion.gesture.configuration.MotionGestureConfiguration import MotionGestureConfiguration
        from ab.org.allbinary.input.motion.gesture.configuration.MotionGestureConfigurationFactory import MotionGestureConfigurationFactory
        configuration = MotionGestureConfigurationFactory.getInstance()
        if not (java_predicate(configuration, "isExecutingActionsAllowed")):
            return NullCompleteMotionGestureReceiver()
        else:
            return ResolveCompleteMotionGestureListener()
# from org.allbinary.input.motion.gesture.configuration.MotionGestureConfiguration import MotionGestureConfiguration
# from org.allbinary.input.motion.gesture.configuration.MotionGestureConfigurationFactory import MotionGestureConfigurationFactory


