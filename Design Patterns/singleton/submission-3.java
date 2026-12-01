static class Singleton {
    private static Singleton instance;
    private String value;

    private Singleton() {

    }

    public static Singleton getInstance() {
        if (Singleton.instance == null) {
            synchronized (Singleton.class) {
                Singleton.instance = new Singleton();
            }
        }

        return Singleton.instance;
    }

    public String getValue() {
        return this.value;
    }

    public void setValue(String value) {
        this.value = value;
    }
    
}
