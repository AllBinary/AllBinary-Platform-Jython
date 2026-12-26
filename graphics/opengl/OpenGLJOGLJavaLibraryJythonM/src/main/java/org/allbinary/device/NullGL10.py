# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.device

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.khronos.opengles.GL10 import GL10


class NullGL10(GL10):
    NULL_GL10 = None
    

    @java_hints(texture="int")
    def glActiveTexture(self, texture):
        return
    

    @java_hints(func="int", ref="float")
    def glAlphaFunc(self, func, ref):
        return
    

    @java_hints(target="int", texture="int")
    def glBindTexture(self, target, texture):
        return
    

    @java_hints(sfactor="int", dfactor="int")
    def glBlendFunc(self, sfactor, dfactor):
        return
    

    @java_hints(mask="int")
    def glClear(self, mask):
        return
    

    @java_hints(red="float", green="float", blue="float", alpha="float")
    def glClearColor(self, red, green, blue, alpha):
        return
    

    @java_hints(depth="float")
    def glClearDepthf(self, depth):
        return
    

    @java_hints(s="int")
    def glClearStencil(self, s):
        return
    

    @java_hints(texture="int")
    def glClientActiveTexture(self, texture):
        return
    

    @java_hints(red="float", green="float", blue="float", alpha="float")
    def glColor4f(self, red, green, blue, alpha):
        return
    

    @java_hints(red="bool", green="bool", blue="bool", alpha="bool")
    def glColorMask(self, red, green, blue, alpha):
        return
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glColorPointer(self, size, type_, stride, pointer):
        return
    

    @java_hints(target="int", level="int", internalformat="int", width="int", height="int", border="int", imageSize="int", data="Buffer")
    def glCompressedTexImage2D(self, target, level, internalformat, width, height, border, imageSize, data):
        return
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", width="int", height="int", format="int", imageSize="int", data="Buffer")
    def glCompressedTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, imageSize, data):
        return
    

    @java_hints(target="int", level="int", internalformat="int", x="int", y="int", width="int", height="int", border="int")
    def glCopyTexImage2D(self, target, level, internalformat, x, y, width, height, border):
        return
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", x="int", y="int", width="int", height="int")
    def glCopyTexSubImage2D(self, target, level, xoffset, yoffset, x, y, width, height):
        return
    

    @java_hints(mode="int")
    def glCullFace(self, mode):
        return
    

    @java_hints(n="int", textures="list[int]", offset="int")
    def glDeleteTextures_j3(self, n, textures, offset):
        return
    

    @java_hints(n="int", textures="IntBuffer")
    def glDeleteTextures_j2(self, n, textures):
        return

    def glDeleteTextures(self, *args):
        implementation = NullGL10.__dict__.get("glDeleteTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glDeleteTextures(*args)
    

    @java_hints(func="int")
    def glDepthFunc(self, func):
        return
    

    @java_hints(flag="bool")
    def glDepthMask(self, flag):
        return
    

    @java_hints(zNear="float", zFar="float")
    def glDepthRangef(self, zNear, zFar):
        return
    

    @java_hints(cap="int")
    def glDisable(self, cap):
        return
    

    @java_hints(array="int")
    def glDisableClientState(self, array):
        return
    

    @java_hints(mode="int", first="int", count="int")
    def glDrawArrays(self, mode, first, count):
        return
    

    @java_hints(mode="int", count="int", type_="int", indices="Buffer")
    def glDrawElements(self, mode, count, type_, indices):
        return
    

    @java_hints(cap="int")
    def glEnable(self, cap):
        return
    

    @java_hints(array="int")
    def glEnableClientState(self, array):
        return
    

    def glFinish(self):
        return
    

    def glFlush(self):
        return
    

    @java_hints(pname="int", param="float")
    def glFogf(self, pname, param):
        return
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glFogfv_j3(self, pname, params, offset):
        return
    

    @java_hints(pname="int", params="FloatBuffer")
    def glFogfv_j2(self, pname, params):
        return

    def glFogfv(self, *args):
        implementation = NullGL10.__dict__.get("glFogfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glFogfv(*args)
    

    @java_hints(mode="int")
    def glFrontFace(self, mode):
        return
    

    @java_hints(left="float", right="float", bottom="float", top="float", zNear="float", zFar="float")
    def glFrustumf(self, left, right, bottom, top, zNear, zFar):
        return
    

    @java_hints(n="int", textures="list[int]", offset="int")
    def glGenTextures_j3(self, n, textures, offset):
        return
    

    @java_hints(n="int", textures="IntBuffer")
    def glGenTextures_j2(self, n, textures):
        return

    def glGenTextures(self, *args):
        implementation = NullGL10.__dict__.get("glGenTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glGenTextures(*args)
    

    def glGetError(self):
        return 0
    

    @java_hints(pname="int", params="list[int]", offset="int")
    def glGetIntegerv_j3(self, pname, params, offset):
        return
    

    @java_hints(pname="int", params="IntBuffer")
    def glGetIntegerv_j2(self, pname, params):
        return

    def glGetIntegerv(self, *args):
        implementation = NullGL10.__dict__.get("glGetIntegerv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glGetIntegerv(*args)
    

    @java_hints(name="int")
    def glGetString(self, name):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(target="int", mode="int")
    def glHint(self, target, mode):
        return
    

    @java_hints(pname="int", param="float")
    def glLightModelf(self, pname, param):
        return
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glLightModelfv_j3(self, pname, params, offset):
        return
    

    @java_hints(pname="int", params="FloatBuffer")
    def glLightModelfv_j2(self, pname, params):
        return

    def glLightModelfv(self, *args):
        implementation = NullGL10.__dict__.get("glLightModelfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLightModelfv(*args)
    

    @java_hints(light="int", pname="int", param="float")
    def glLightf(self, light, pname, param):
        return
    

    @java_hints(light="int", pname="int", params="list[float]", offset="int")
    def glLightfv_j4(self, light, pname, params, offset):
        return
    

    @java_hints(light="int", pname="int", params="FloatBuffer")
    def glLightfv_j3(self, light, pname, params):
        return

    def glLightfv(self, *args):
        implementation = NullGL10.__dict__.get("glLightfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLightfv(*args)
    

    @java_hints(width="float")
    def glLineWidth(self, width):
        return
    

    def glLoadIdentity(self):
        return
    

    @java_hints(m="list[float]", offset="int")
    def glLoadMatrixf_j2(self, m, offset):
        return
    

    @java_hints(m="FloatBuffer")
    def glLoadMatrixf_j1(self, m):
        return

    def glLoadMatrixf(self, *args):
        implementation = NullGL10.__dict__.get("glLoadMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLoadMatrixf(*args)
    

    @java_hints(opcode="int")
    def glLogicOp(self, opcode):
        return
    

    @java_hints(face="int", pname="int", param="float")
    def glMaterialf(self, face, pname, param):
        return
    

    @java_hints(face="int", pname="int", params="list[float]", offset="int")
    def glMaterialfv_j4(self, face, pname, params, offset):
        return
    

    @java_hints(face="int", pname="int", params="FloatBuffer")
    def glMaterialfv_j3(self, face, pname, params):
        return

    def glMaterialfv(self, *args):
        implementation = NullGL10.__dict__.get("glMaterialfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glMaterialfv(*args)
    

    @java_hints(mode="int")
    def glMatrixMode(self, mode):
        return
    

    @java_hints(m="list[float]", offset="int")
    def glMultMatrixf_j2(self, m, offset):
        return
    

    @java_hints(m="FloatBuffer")
    def glMultMatrixf_j1(self, m):
        return

    def glMultMatrixf(self, *args):
        implementation = NullGL10.__dict__.get("glMultMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glMultMatrixf(*args)
    

    @java_hints(target="int", s="float", t="float", r="float", q="float")
    def glMultiTexCoord4f(self, target, s, t, r, q):
        return
    

    @java_hints(nx="float", ny="float", nz="float")
    def glNormal3f(self, nx, ny, nz):
        return
    

    @java_hints(type_="int", stride="int", pointer="Buffer")
    def glNormalPointer(self, type_, stride, pointer):
        return
    

    @java_hints(left="float", right="float", bottom="float", top="float", zNear="float", zFar="float")
    def glOrthof(self, left, right, bottom, top, zNear, zFar):
        return
    

    @java_hints(pname="int", param="int")
    def glPixelStorei(self, pname, param):
        return
    

    @java_hints(size="float")
    def glPointSize(self, size):
        return
    

    @java_hints(factor="float", units="float")
    def glPolygonOffset(self, factor, units):
        return
    

    def glPopMatrix(self):
        return
    

    def glPushMatrix(self):
        return
    

    @java_hints(x="int", y="int", width="int", height="int", format="int", type_="int", pixels="Buffer")
    def glReadPixels(self, x, y, width, height, format, type_, pixels):
        return
    

    @java_hints(angle="float", x="float", y="float", z="float")
    def glRotatef(self, angle, x, y, z):
        return
    

    @java_hints(angle="int", x="int", y="int", z="int")
    def glRotatex(self, angle, x, y, z):
        return
    

    @java_hints(value="float", invert="bool")
    def glSampleCoverage(self, value, invert):
        return
    

    @java_hints(x="float", y="float", z="float")
    def glScalef(self, x, y, z):
        return
    

    @java_hints(x="int", y="int", z="int")
    def glScalex(self, x, y, z):
        return
    

    @java_hints(x="int", y="int", width="int", height="int")
    def glScissor(self, x, y, width, height):
        return
    

    @java_hints(mode="int")
    def glShadeModel(self, mode):
        return
    

    @java_hints(func="int", ref="int", mask="int")
    def glStencilFunc(self, func, ref, mask):
        return
    

    @java_hints(mask="int")
    def glStencilMask(self, mask):
        return
    

    @java_hints(fail="int", zfail="int", zpass="int")
    def glStencilOp(self, fail, zfail, zpass):
        return
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glTexCoordPointer(self, size, type_, stride, pointer):
        return
    

    @java_hints(target="int", pname="int", param="float")
    def glTexEnvf(self, target, pname, param):
        return
    

    @java_hints(target="int", pname="int", params="list[float]", offset="int")
    def glTexEnvfv_j4(self, target, pname, params, offset):
        return
    

    @java_hints(target="int", pname="int", params="FloatBuffer")
    def glTexEnvfv_j3(self, target, pname, params):
        return

    def glTexEnvfv(self, *args):
        implementation = NullGL10.__dict__.get("glTexEnvfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glTexEnvfv(*args)
    

    @java_hints(target="int", level="int", internalformat="int", width="int", height="int", border="int", format="int", type_="int", pixels="Buffer")
    def glTexImage2D(self, target, level, internalformat, width, height, border, format, type_, pixels):
        return
    

    @java_hints(target="int", pname="int", param="float")
    def glTexParameterf(self, target, pname, param):
        return
    

    @java_hints(target="int", pname="int", param="int")
    def glTexParameteri(self, target, pname, param):
        return
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", width="int", height="int", format="int", type_="int", pixels="Buffer")
    def glTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, type_, pixels):
        return
    

    @java_hints(x="float", y="float", z="float")
    def glTranslatef(self, x, y, z):
        return
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glVertexPointer(self, size, type_, stride, pointer):
        return
    

    @java_hints(x="int", y="int", width="int", height="int")
    def glViewport(self, x, y, width, height):
        return
    

    @java_hints(i="int")
    def glBegin(self, i):
        return
    

    def glEnd(self):
        return
    

    @java_hints(f="float", f2="float", f3="float")
    def glVertex3f(self, f, f2, f3):
        return
    

    @java_hints(i="int", i1="int")
    def glPolygonMode(self, i, i1):
        return
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer
# from org.allbinary.logic.string.StringUtil import StringUtil


def _NullGL10_NULL_GL10():
    return NullGL10()

lazy_static(NullGL10, "NULL_GL10", _NullGL10_NULL_GL10)

