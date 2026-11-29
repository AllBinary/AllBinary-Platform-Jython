# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package javax.microedition.khronos.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.javax.microedition.khronos.opengles.GL import GL


# Java interface
@java_inherited_overloads
class GL11Ext(GL):
    GL_MATRIX_INDEX_ARRAY_BUFFER_BINDING_OES = 35742
    GL_MATRIX_INDEX_ARRAY_OES = 34884
    GL_MATRIX_INDEX_ARRAY_POINTER_OES = 34889
    GL_MATRIX_INDEX_ARRAY_SIZE_OES = 34886
    GL_MATRIX_INDEX_ARRAY_STRIDE_OES = 34888
    GL_MATRIX_INDEX_ARRAY_TYPE_OES = 34887
    GL_MATRIX_PALETTE_OES = 34880
    GL_MAX_PALETTE_MATRICES_OES = 34882
    GL_MAX_VERTEX_UNITS_OES = 34468
    GL_TEXTURE_CROP_RECT_OES = 35741
    GL_WEIGHT_ARRAY_BUFFER_BINDING_OES = 34974
    GL_WEIGHT_ARRAY_OES = 34477
    GL_WEIGHT_ARRAY_POINTER_OES = 34476
    GL_WEIGHT_ARRAY_SIZE_OES = 34475
    GL_WEIGHT_ARRAY_STRIDE_OES = 34474
    GL_WEIGHT_ARRAY_TYPE_OES = 34473
    

    def glTexParameterfv(self, target, pname, param, offset):
        raise NotImplementedError()
    

    def glCurrentPaletteMatrixOES(self, matrixpaletteindex):
        raise NotImplementedError()
    

    def glDrawTexfOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    def glDrawTexfvOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    def glDrawTexfvOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexfvOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexfvOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexfvOES(*args)
    

    def glDrawTexiOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    def glDrawTexivOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    def glDrawTexivOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexivOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexivOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexivOES(*args)
    

    def glDrawTexsOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    def glDrawTexsvOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    def glDrawTexsvOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexsvOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexsvOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexsvOES(*args)
    

    def glDrawTexxOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    def glDrawTexxvOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    def glDrawTexxvOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexxvOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexxvOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexxvOES(*args)
    

    def glEnable(self, cap):
        raise NotImplementedError()
    

    def glEnableClientState(self, array):
        raise NotImplementedError()
    

    def glLoadPaletteFromModelViewMatrixOES(self):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def glMatrixIndexPointerOES_j4_1(self, size, type_, stride, pointer):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def glMatrixIndexPointerOES_j4_2(self, size, type_, stride, offset):
        raise NotImplementedError()

    def glMatrixIndexPointerOES(self, *args):
        if len(args) == 4 and True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool) and (args[3] is None or any(base.__name__ == "Buffer" for base in type(args[3]).__mro__)):
            return GL11Ext.__dict__["glMatrixIndexPointerOES_j4_1"].__get__(self, GL11Ext)(*args)
        if len(args) == 4:
            return GL11Ext.__dict__["glMatrixIndexPointerOES_j4_2"].__get__(self, GL11Ext)(*args)
        implementation = GL11Ext.__dict__.get("glMatrixIndexPointerOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glMatrixIndexPointerOES(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def glWeightPointerOES_j4_1(self, size, type_, stride, pointer):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def glWeightPointerOES_j4_2(self, size, type_, stride, offset):
        raise NotImplementedError()

    def glWeightPointerOES(self, *args):
        if len(args) == 4 and True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool) and (args[3] is None or any(base.__name__ == "Buffer" for base in type(args[3]).__mro__)):
            return GL11Ext.__dict__["glWeightPointerOES_j4_1"].__get__(self, GL11Ext)(*args)
        if len(args) == 4:
            return GL11Ext.__dict__["glWeightPointerOES_j4_2"].__get__(self, GL11Ext)(*args)
        implementation = GL11Ext.__dict__.get("glWeightPointerOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glWeightPointerOES(*args)
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer
# from java.nio.ShortBuffer import ShortBuffer


