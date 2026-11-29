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

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.khronos.opengles.GL10 import GL10


class NullGL10(GL10):
    NULL_GL10 = None
    

    def glActiveTexture(self, texture):
        return
    

    def glAlphaFunc(self, func, ref):
        return
    

    def glAlphaFuncx(self, func, ref):
        pass
    

    def glBindTexture(self, target, texture):
        return
    

    def glBlendFunc(self, sfactor, dfactor):
        return
    

    def glClear(self, mask):
        return
    

    def glClearColor(self, red, green, blue, alpha):
        return
    

    def glClearColorx(self, red, green, blue, alpha):
        pass
    

    def glClearDepthf(self, depth):
        return
    

    def glClearDepthx(self, depth):
        pass
    

    def glClearStencil(self, s):
        return
    

    def glClientActiveTexture(self, texture):
        return
    

    def glColor4f(self, red, green, blue, alpha):
        return
    

    def glColor4x(self, red, green, blue, alpha):
        pass
    

    def glColorMask(self, red, green, blue, alpha):
        return
    

    def glColorPointer(self, size, type_, stride, pointer):
        return
    

    def glCompressedTexImage2D(self, target, level, internalformat, width, height, border, imageSize, data):
        return
    

    def glCompressedTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, imageSize, data):
        return
    

    def glCopyTexImage2D(self, target, level, internalformat, x, y, width, height, border):
        return
    

    def glCopyTexSubImage2D(self, target, level, xoffset, yoffset, x, y, width, height):
        return
    

    def glCullFace(self, mode):
        return
    

    def glDeleteTextures_j3(self, n, textures, offset):
        return
    

    def glDeleteTextures_j2(self, n, textures):
        return

    def glDeleteTextures(self, *args):
        implementation = NullGL10.__dict__.get("glDeleteTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glDeleteTextures(*args)
    

    def glDepthFunc(self, func):
        return
    

    def glDepthMask(self, flag):
        return
    

    def glDepthRangef(self, zNear, zFar):
        return
    

    def glDepthRangex(self, zNear, zFar):
        pass
    

    def glDisable(self, cap):
        return
    

    def glDisableClientState(self, array):
        return
    

    def glDrawArrays(self, mode, first, count):
        return
    

    def glDrawElements(self, mode, count, type_, indices):
        return
    

    def glEnable(self, cap):
        return
    

    def glEnableClientState(self, array):
        return
    

    def glFinish(self):
        return
    

    def glFlush(self):
        return
    

    def glFogf(self, pname, param):
        return
    

    def glFogfv_j3(self, pname, params, offset):
        return
    

    def glFogfv_j2(self, pname, params):
        return

    def glFogfv(self, *args):
        implementation = NullGL10.__dict__.get("glFogfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glFogfv(*args)
    

    def glFogx(self, pname, param):
        pass
    

    def glFogxv_j3(self, pname, params, offset):
        pass
    

    def glFogxv_j2(self, pname, params):
        pass

    def glFogxv(self, *args):
        implementation = NullGL10.__dict__.get("glFogxv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glFogxv(*args)
    

    def glFrontFace(self, mode):
        return
    

    def glFrustumf(self, left, right, bottom, top, zNear, zFar):
        return
    

    def glFrustumx(self, left, right, bottom, top, zNear, zFar):
        pass
    

    def glGenTextures_j3(self, n, textures, offset):
        return
    

    def glGenTextures_j2(self, n, textures):
        return

    def glGenTextures(self, *args):
        implementation = NullGL10.__dict__.get("glGenTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glGenTextures(*args)
    

    def glGetError(self):
        return 0
    

    def glGetIntegerv_j3(self, pname, params, offset):
        return
    

    def glGetIntegerv_j2(self, pname, params):
        return

    def glGetIntegerv(self, *args):
        implementation = NullGL10.__dict__.get("glGetIntegerv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glGetIntegerv(*args)
    

    def glGetString(self, name):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def glHint(self, target, mode):
        return
    

    def glLightModelf(self, pname, param):
        return
    

    def glLightModelfv_j3(self, pname, params, offset):
        return
    

    def glLightModelfv_j2(self, pname, params):
        return

    def glLightModelfv(self, *args):
        implementation = NullGL10.__dict__.get("glLightModelfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLightModelfv(*args)
    

    def glLightModelx(self, pname, param):
        pass
    

    def glLightModelxv_j3(self, pname, params, offset):
        pass
    

    def glLightModelxv_j2(self, pname, params):
        pass

    def glLightModelxv(self, *args):
        implementation = NullGL10.__dict__.get("glLightModelxv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLightModelxv(*args)
    

    def glLightf(self, light, pname, param):
        return
    

    def glLightfv_j4(self, light, pname, params, offset):
        return
    

    def glLightfv_j3(self, light, pname, params):
        return

    def glLightfv(self, *args):
        implementation = NullGL10.__dict__.get("glLightfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLightfv(*args)
    

    def glLightx(self, light, pname, param):
        pass
    

    def glLightxv_j4(self, light, pname, params, offset):
        pass
    

    def glLightxv_j3(self, light, pname, params):
        pass

    def glLightxv(self, *args):
        implementation = NullGL10.__dict__.get("glLightxv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLightxv(*args)
    

    def glLineWidth(self, width):
        return
    

    def glLineWidthx(self, width):
        pass
    

    def glLoadIdentity(self):
        return
    

    def glLoadMatrixf_j2(self, m, offset):
        return
    

    def glLoadMatrixf_j1(self, m):
        return

    def glLoadMatrixf(self, *args):
        implementation = NullGL10.__dict__.get("glLoadMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLoadMatrixf(*args)
    

    def glLoadMatrixx_j2(self, m, offset):
        pass
    

    def glLoadMatrixx_j1(self, m):
        pass

    def glLoadMatrixx(self, *args):
        implementation = NullGL10.__dict__.get("glLoadMatrixx_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glLoadMatrixx(*args)
    

    def glLogicOp(self, opcode):
        return
    

    def glMaterialf(self, face, pname, param):
        return
    

    def glMaterialfv_j4(self, face, pname, params, offset):
        return
    

    def glMaterialfv_j3(self, face, pname, params):
        return

    def glMaterialfv(self, *args):
        implementation = NullGL10.__dict__.get("glMaterialfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glMaterialfv(*args)
    

    def glMaterialx(self, face, pname, param):
        pass
    

    def glMaterialxv_j4(self, face, pname, params, offset):
        pass
    

    def glMaterialxv_j3(self, face, pname, params):
        pass

    def glMaterialxv(self, *args):
        implementation = NullGL10.__dict__.get("glMaterialxv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glMaterialxv(*args)
    

    def glMatrixMode(self, mode):
        return
    

    def glMultMatrixf_j2(self, m, offset):
        return
    

    def glMultMatrixf_j1(self, m):
        return

    def glMultMatrixf(self, *args):
        implementation = NullGL10.__dict__.get("glMultMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glMultMatrixf(*args)
    

    def glMultMatrixx_j2(self, m, offset):
        pass
    

    def glMultMatrixx_j1(self, m):
        pass

    def glMultMatrixx(self, *args):
        implementation = NullGL10.__dict__.get("glMultMatrixx_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glMultMatrixx(*args)
    

    def glMultiTexCoord4f(self, target, s, t, r, q):
        return
    

    def glMultiTexCoord4x(self, target, s, t, r, q):
        pass
    

    def glNormal3f(self, nx, ny, nz):
        return
    

    def glNormal3x(self, nx, ny, nz):
        pass
    

    def glNormalPointer(self, type_, stride, pointer):
        return
    

    def glOrthof(self, left, right, bottom, top, zNear, zFar):
        return
    

    def glOrthox(self, left, right, bottom, top, zNear, zFar):
        pass
    

    def glPixelStorei(self, pname, param):
        return
    

    def glPointSize(self, size):
        return
    

    def glPointSizex(self, size):
        pass
    

    def glPolygonOffset(self, factor, units):
        return
    

    def glPolygonOffsetx(self, factor, units):
        pass
    

    def glPopMatrix(self):
        return
    

    def glPushMatrix(self):
        return
    

    def glReadPixels(self, x, y, width, height, format, type_, pixels):
        return
    

    def glRotatef(self, angle, x, y, z):
        return
    

    def glRotatex(self, angle, x, y, z):
        return
    

    def glSampleCoverage(self, value, invert):
        return
    

    def glSampleCoveragex(self, value, invert):
        pass
    

    def glScalef(self, x, y, z):
        return
    

    def glScalex(self, x, y, z):
        return
    

    def glScissor(self, x, y, width, height):
        return
    

    def glShadeModel(self, mode):
        return
    

    def glStencilFunc(self, func, ref, mask):
        return
    

    def glStencilMask(self, mask):
        return
    

    def glStencilOp(self, fail, zfail, zpass):
        return
    

    def glTexCoordPointer(self, size, type_, stride, pointer):
        return
    

    def glTexEnvf(self, target, pname, param):
        return
    

    def glTexEnvfv_j4(self, target, pname, params, offset):
        return
    

    def glTexEnvfv_j3(self, target, pname, params):
        return

    def glTexEnvfv(self, *args):
        implementation = NullGL10.__dict__.get("glTexEnvfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glTexEnvfv(*args)
    

    def glTexEnvx(self, target, pname, param):
        pass
    

    def glTexEnvxv_j4(self, target, pname, params, offset):
        pass
    

    def glTexEnvxv_j3(self, target, pname, params):
        pass

    def glTexEnvxv(self, *args):
        implementation = NullGL10.__dict__.get("glTexEnvxv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullGL10)(*args)
        return super(NullGL10, self).glTexEnvxv(*args)
    

    def glTexImage2D(self, target, level, internalformat, width, height, border, format, type_, pixels):
        return
    

    def glTexParameterf(self, target, pname, param):
        return
    

    def glTexParameterx(self, target, pname, param):
        pass
    

    def glTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, type_, pixels):
        return
    

    def glTranslatef(self, x, y, z):
        return
    

    def glTranslatex(self, x, y, z):
        pass
    

    def glVertexPointer(self, size, type_, stride, pointer):
        return
    

    def glViewport(self, x, y, width, height):
        return
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer
# from org.allbinary.logic.string.StringUtil import StringUtil


def _NullGL10_NULL_GL10():
    return NullGL10()

lazy_static(NullGL10, "NULL_GL10", _NullGL10_NULL_GL10)

