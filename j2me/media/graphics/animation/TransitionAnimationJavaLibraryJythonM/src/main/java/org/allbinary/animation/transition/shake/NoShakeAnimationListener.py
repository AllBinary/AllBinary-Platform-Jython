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
# package org.allbinary.animation.transition.shake

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.animation.transition.shake.ShakeAnimationListener import ShakeAnimationListener


@java_inherited_overloads
class NoShakeAnimationListener(ShakeAnimationListener):
    NO_SHAKE_ANIMATION_LISTENER = None

    def __init__(self):
        super(NoShakeAnimationListener, self).__init__()


def _NoShakeAnimationListener_NO_SHAKE_ANIMATION_LISTENER():
    return NoShakeAnimationListener()

lazy_static(NoShakeAnimationListener, "NO_SHAKE_ANIMATION_LISTENER", _NoShakeAnimationListener_NO_SHAKE_ANIMATION_LISTENER)

