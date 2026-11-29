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
# package org.allbinary.physics.movement

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.physics.movement.BasicConstantVelocityMovement import BasicConstantVelocityMovement


@java_inherited_overloads
class NoBasicConstantVelocityMovement(BasicConstantVelocityMovement):
    

    def __init__(self):
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        super(NoBasicConstantVelocityMovement, self).__init__(BasicDecimal.ZERO_BIGDECIMAL, BasicVelocityProperties())
    

    # throws Exception
    def process(self, layer):
        from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
        pass
# from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


