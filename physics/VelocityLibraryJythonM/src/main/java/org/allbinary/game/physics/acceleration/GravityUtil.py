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
# package org.allbinary.game.physics.acceleration

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GravityUtil(object):
    instance = None

    def _init_fields(self):
        self.GAME_GRAVITY_VELOCITY = 1800
        self.MAX_GAME_VELOCITY = 18000

    def __init__(self):
        GravityUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GravityUtil.instance
    

    def process(self, velocityProperties, customGravity):
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        velocityProperties.getVelocityYBasicDecimalP().addint(customGravity)
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties


def _GravityUtil_instance():
    return GravityUtil()

lazy_static(GravityUtil, "instance", _GravityUtil_instance)

