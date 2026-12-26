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
# package org.allbinary.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import math
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GLUtil(object):
    instance = None

    def _init_fields(self):
        self.BYTES_PER_FLOAT = 4
        self.NULL_FLOAT_BUFFER = ByteBuffer.allocateDirect(0).asFloatBuffer()

    def __init__(self):
        GLUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GLUtil.instance
    

    @java_hints(p_a="float", p_b="float", p_c="float")
    def makeFloatBuffer3(self, p_a, p_b, p_c):
        b = ByteBuffer.allocateDirect((_jw if [_jw for _jw in (3 * self.BYTES_PER_FLOAT,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        b.order(ByteOrder.nativeOrder())
        buffer = b.asFloatBuffer()
        buffer.put(p_a)
        buffer.put(p_b)
        buffer.put(p_c)
        self.position(buffer, 0)
        return buffer
    

    @java_hints(p_a="float", p_b="float", p_c="float", p_d="float")
    def makeFloatBuffer4(self, p_a, p_b, p_c, p_d):
        b = ByteBuffer.allocateDirect((_jw if [_jw for _jw in (4 * self.BYTES_PER_FLOAT,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        b.order(ByteOrder.nativeOrder())
        buffer = b.asFloatBuffer()
        buffer.put(p_a)
        buffer.put(p_b)
        buffer.put(p_c)
        buffer.put(p_d)
        self.position(buffer, 0)
        return buffer
    

    @java_hints(byteBuffer="ByteBuffer")
    def makeFloatBuffer(self, byteBuffer):
        b = ByteBuffer.allocateDirect(byteBuffer.limit() * self.BYTES_PER_FLOAT)
        b.order(ByteOrder.nativeOrder())
        buffer = b.asFloatBuffer()
        unsigned = 0
        v = 0.0
        while java_predicate(byteBuffer, "hasRemaining"):
            unsigned = (int(byteBuffer.get())) & 0xFF
            v = (float(unsigned)) / 255.0
            buffer.put(v)
        self.position(buffer, 0)
        return buffer
    

    @java_hints(buffer="Buffer", newPosition="int")
    def position(self, buffer, newPosition):
        return buffer.position(newPosition)
    

    @java_hints(uvs="list[float]", angleDegrees="float", pivotU="float", pivotV="float")
    def rotateUVs(self, uvs, angleDegrees, pivotU, pivotV):
        angleRad = math.radians(angleDegrees)
        cosA = math.cos(angleRad)
        sinA = math.sin(angleRad)
        for i in range(0, len(uvs), 2):
            u = uvs[i]
            v = uvs[i + 1]
            du = u - pivotU
            dv = v - pivotV
            ru = (du * cosA - dv * sinA) + pivotU
            rv = (du * sinA + dv * cosA) + pivotV
            uvs[i] = ru
            uvs[i + 1] = rv
# from java.nio.Buffer import Buffer
# from java.nio.ByteBuffer import ByteBuffer
# from java.nio.ByteOrder import ByteOrder
# from java.nio.FloatBuffer import FloatBuffer


def _GLUtil_instance():
    return GLUtil()

lazy_static(GLUtil, "instance", _GLUtil_instance)

