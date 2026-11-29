# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.physics.velocity

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.physics.velocity.VelocityBehaviorBase import VelocityBehaviorBase


@java_inherited_overloads
class NoDragVelocityBehavior(VelocityBehaviorBase):
    instance = None

    def __init__(self):
        super(NoDragVelocityBehavior, self).__init__()


def _NoDragVelocityBehavior_instance():
    return NoDragVelocityBehavior()

lazy_static(NoDragVelocityBehavior, "instance", _NoDragVelocityBehavior_instance)

