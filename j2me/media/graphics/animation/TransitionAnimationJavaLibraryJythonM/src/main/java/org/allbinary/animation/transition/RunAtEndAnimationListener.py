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
# package org.allbinary.animation.transition

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.animation.transition.AnimationListenerInterface import AnimationListenerInterface


class RunAtEndAnimationListener(AnimationListenerInterface):

    def _init_fields(self):
        if "runnable" not in vars(self): self.runnable = None
    

    def __init__(self, runnable):
        RunAtEndAnimationListener._init_fields(self)
        self.runnable = runnable
    

    def onPlatformAnimationStart(self):
        pass
    

    def onPlatformAnimationEnd(self):
        pass
    

    def onPlatformAnimationRepeat(self):
        pass


